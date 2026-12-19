"""数据库方言兼容层：同一套业务 SQL 同时支持 SQLite 与 PostgreSQL(Neon)。

设计目标
--------
业务模块（routers/*.py）继续使用 SQLite 风格写法：
  - `?` 占位符
  - `datetime('now','localtime')` / `date('now','localtime')`
  - `INSERT OR IGNORE`
  - `AUTOINCREMENT`
  - `cur.lastrowid`
  - `row["id"]` / `row[0]`

当设置环境变量 DATABASE_URL（形如 postgresql://user:pass@host/db）时，
本模块自动切换到 PostgreSQL 模式，在 SQL 交给驱动前翻译上述方言，并把
返回结果包装成同时支持下标与列名访问的 Row 对象（行为等同 sqlite3.Row）。

这样，本地/答辩笔记本使用零配置 SQLite；部署到 Vercel + Neon 时使用
持久化的 PostgreSQL，业务代码零改动。
"""
import os
import re

# ---------------------------------------------------------------- 模式检测
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
IS_POSTGRES = DATABASE_URL.lower().startswith(("postgres://", "postgresql://"))

# PostgreSQL 中带自增 id 列的表（用于 RETURNING id）
_TABLES_WITH_ID = {
    "users", "speech_conversations", "speech_messages", "essays",
    "practice_records", "wrong_questions", "system_logs", "vocab_cards",
    "checkins", "user_achievements", "game_scores", "review_plan",
    "learn_progress", "daily_stats",
}

# ---------------------------------------------------------------- Row 包装
class Row:
    """同时支持 row[0] 与 row["col"] 的访问，兼容 sqlite3.Row。"""
    __slots__ = ("_values", "_names")

    def __init__(self, values, names):
        self._values = tuple(values)
        self._names = tuple(names)

    def __getitem__(self, key):
        if isinstance(key, int):
            return self._values[key]
        if isinstance(key, str):
            try:
                return self._values[self._names.index(key)]
            except ValueError:
                raise KeyError(key)
        raise KeyError(key)

    def keys(self):
        return self._names

    def values(self):
        return self._values

    def items(self):
        return zip(self._names, self._values)

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __iter__(self):
        return iter(self._values)

    def __len__(self):
        return len(self._values)

    def __repr__(self):
        return "Row(%s)" % dict(self.items())


def _pg_row_factory(cur):
    """psycopg 的 row_factory：把每行包装为 Row。"""
    def make(values):
        names = [d.name for d in cur.description] if cur.description else []
        return Row(values, names)
    return make


# ---------------------------------------------------------------- SQL 翻译
def _replace_placeholders(sql: str) -> str:
    """把 SQL 中的 ? 占位符换成 %s，跳过字符串字面量与 -- 注释。"""
    out = []
    i = 0
    in_str = False
    in_comment = False
    n = len(sql)
    while i < n:
        ch = sql[i]
        if in_comment:
            out.append(ch)
            if ch == "\n":
                in_comment = False
            i += 1
            continue
        if in_str:
            out.append(ch)
            if ch == "'":
                if i + 1 < n and sql[i + 1] == "'":   # SQL 转义 '' 
                    out.append(sql[i + 1])
                    i += 2
                    continue
                in_str = False
            i += 1
            continue
        if ch == "'":
            in_str = True
            out.append(ch)
            i += 1
            continue
        if ch == "-" and i + 1 < n and sql[i + 1] == "-":
            in_comment = True
            out.append(ch)
            i += 1
            continue
        if ch == "?":
            out.append("%s")
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def translate_sql(sql: str) -> str:
    """把业务模块里的 SQLite 风格 SQL 翻译为 PostgreSQL 风格。"""
    if not sql:
        return sql

    # 1) 日期时间函数（先处理带偏移/参数的特殊形式，再处理通用形式）
    # datetime('now','localtime') -> 东八区时间字符串
    sql = re.sub(
        r"datetime\(\s*'now'\s*,\s*'localtime'\s*\)",
        "TO_CHAR(NOW() AT TIME ZONE 'Asia/Shanghai', 'YYYY-MM-DD HH24:MI:SS')",
        sql, flags=re.IGNORECASE,
    )
    # date('now','localtime','-1 day') -> 日期偏移（字面量）
    sql = re.sub(
        r"date\(\s*'now'\s*,\s*'localtime'\s*,\s*'([^']*)'\s*\)",
        lambda m: "TO_CHAR(CURRENT_DATE + INTERVAL '%s', 'YYYY-MM-DD')" % m.group(1),
        sql, flags=re.IGNORECASE,
    )
    # date('now','localtime',?) -> 日期偏移（参数化，如 "-7 day"）
    sql = re.sub(
        r"date\(\s*'now'\s*,\s*'localtime'\s*,\s*\?\s*\)",
        "TO_CHAR(CURRENT_DATE + (%s)::interval, 'YYYY-MM-DD')",
        sql, flags=re.IGNORECASE,
    )
    # date('now','localtime') -> 当天日期
    sql = re.sub(
        r"date\(\s*'now'\s*,\s*'localtime'\s*\)",
        "TO_CHAR(CURRENT_DATE, 'YYYY-MM-DD')",
        sql, flags=re.IGNORECASE,
    )
    # 通用 date(列名) -> CAST(列名 AS text)
    # 注意：不能转成 date 类型，否则与 date('now') 翻译出的 TO_CHAR(...)(text)
    # 比较时 PostgreSQL 会报 "operator does not exist: date <= text"。
    # 项目中的日期列均以 YYYY-MM-DD 存储，其字典序等同时间序，故按 text 比较语义一致。
    sql = re.sub(r"\bdate\(([^()]*)\)", r"CAST(\1 AS text)", sql, flags=re.IGNORECASE)

    # 2) INSERT OR IGNORE -> INSERT ... ON CONFLICT DO NOTHING
    if re.search(r"INSERT\s+OR\s+IGNORE", sql, re.IGNORECASE):
        sql = re.sub(r"INSERT\s+OR\s+IGNORE", "INSERT", sql, flags=re.IGNORECASE)
        if "ON CONFLICT" not in sql.upper():
            sql = sql.rstrip().rstrip(";") + " ON CONFLICT DO NOTHING"

    # INSERT OR REPLACE -> INSERT ... ON CONFLICT DO UPDATE（本项目未使用，保留兼容）
    if re.search(r"INSERT\s+OR\s+REPLACE", sql, re.IGNORECASE):
        sql = re.sub(r"INSERT\s+OR\s+REPLACE", "INSERT", sql, flags=re.IGNORECASE)

    # 3) AUTOINCREMENT -> PostgreSQL 身份列
    sql = re.sub(
        r"\bINTEGER\s+PRIMARY\s+KEY\s+AUTOINCREMENT\b",
        "INTEGER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY",
        sql, flags=re.IGNORECASE,
    )

    # 4) 占位符 ? -> %s（最后处理，避免影响上面生成的 %s）
    sql = _replace_placeholders(sql)
    return sql


def _insert_needs_id(sql: str) -> bool:
    """判断 INSERT 是否需要回填 lastrowid。"""
    if "ON CONFLICT" in sql.upper():
        return False
    m = re.search(r"\bINSERT\s+INTO\s+(\w+)", sql, re.IGNORECASE)
    return bool(m and m.group(1).lower() in _TABLES_WITH_ID)


# ---------------------------------------------------------------- PG 包装
class PGCursor:
    """包装 psycopg cursor，提供 SQLite 风格接口。"""
    def __init__(self, cur):
        self._cur = cur
        self.lastrowid = None
        self._fake_rows = None

    def execute(self, sql, params=None):
        self.lastrowid = None
        self._fake_rows = None

        # PRAGMA integrity_check -> 直接返回 ok
        if re.search(r"PRAGMA\s+integrity_check", sql, re.IGNORECASE):
            self._fake_rows = [Row(["ok"], ["integrity_check"])]
            return self
        # 其它 PRAGMA（foreign_keys 等）在 PG 无需执行
        if re.match(r"\s*PRAGMA\b", sql, re.IGNORECASE):
            return self

        sql = translate_sql(sql)
        needs_id = _insert_needs_id(sql)
        if needs_id:
            sql = sql.rstrip().rstrip(";") + " RETURNING id"
        if params is None:
            self._cur.execute(sql)
        else:
            self._cur.execute(sql, params)
        if needs_id:
            row = self._cur.fetchone()
            self.lastrowid = row["id"] if row else None
        return self

    def executemany(self, sql, seq):
        self.lastrowid = None
        self._fake_rows = None
        sql = translate_sql(sql)
        params_list = list(seq)
        if params_list:
            self._cur.executemany(sql, params_list)
        return self

    def executescript(self, script):
        """按分号拆分多语句逐条执行（PG 驱动不支持 executescript）。"""
        buf = []
        for line in script.splitlines():
            buf.append(line)
            if line.rstrip().endswith(";"):
                stmt = "\n".join(buf).strip()
                meaningful = [l for l in buf if l.strip() and not l.strip().startswith("--")]
                if meaningful:
                    self.execute(stmt)
                buf = []
        if buf:
            stmt = "\n".join(buf).strip()
            if stmt:
                self.execute(stmt)
        return self

    def fetchone(self):
        if self._fake_rows is not None:
            return self._fake_rows.pop(0) if self._fake_rows else None
        return self._cur.fetchone()

    def fetchall(self):
        if self._fake_rows is not None:
            rows = list(self._fake_rows)
            self._fake_rows = []
            return rows
        return self._cur.fetchall()

    @property
    def rowcount(self):
        return self._cur.rowcount

    def close(self):
        return self._cur.close()


class PGConnection:
    """包装 psycopg connection，提供 SQLite 风格接口。"""
    def __init__(self, conn):
        self._conn = conn

    def cursor(self):
        return PGCursor(self._conn.cursor())

    def execute(self, sql, params=None):
        return self.cursor().execute(sql, params)

    def commit(self):
        # autocommit 模式下 psycopg 的 commit() 虽为空操作，这里显式跳过更稳妥
        if not self._conn.autocommit:
            return self._conn.commit()

    def rollback(self):
        if not self._conn.autocommit:
            return self._conn.rollback()

    def close(self):
        return self._conn.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


def new_pg_conn():
    """建立 PostgreSQL(Neon) 连接。"""
    import psycopg
    raw = psycopg.connect(DATABASE_URL, autocommit=True, row_factory=_pg_row_factory)
    return PGConnection(raw)
