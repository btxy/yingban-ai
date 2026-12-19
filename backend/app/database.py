"""SQLite 数据库层：连接、建表、预置数据。

工程说明：
- 采用 SQLite 零配置数据库，适合课程设计演示与单机部署；
- 所有建表语句均为 CREATE TABLE IF NOT EXISTS，init_db 幂等可重复调用；
- 表结构设计兼顾原有学习功能与本项目新增的创新功能（识图生词本、
  艾宾浩斯复习计划、每日打卡、成就徽章、游戏化排行榜、每日学习统计）。
"""
import os
import sqlite3
import hashlib

from . import db_compat

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "english_tutor.db")

# 图片上传目录（识图背单词功能）
UPLOAD_DIR = os.path.join(DATA_DIR, "uploads")


def get_conn():
    """获取数据库连接。

    未设置 DATABASE_URL 时使用本地 SQLite（默认，零配置）；
    设置 DATABASE_URL=postgresql://... 时使用 Neon PostgreSQL（云端持久化）。
    """
    if db_compat.IS_POSTGRES:
        return db_compat.new_pg_conn()
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """建表并写入预置数据（幂等：表已存在则不重复初始化）。"""
    conn = get_conn()
    cur = conn.cursor()
    cur.executescript(
        """
        /* ============ 原有核心业务表 ============ */
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'student',
            real_name TEXT DEFAULT '',
            grade TEXT DEFAULT '',
            english_level TEXT DEFAULT '四级',
            avatar TEXT DEFAULT '',
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS tokens (
            token TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL,
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS speech_conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            scene TEXT DEFAULT '日常对话',
            title TEXT DEFAULT '',
            status TEXT DEFAULT 'active',
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS speech_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            feedback TEXT DEFAULT '',
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS essays (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            essay_type TEXT DEFAULT '议论文',
            content TEXT NOT NULL,
            score INTEGER DEFAULT 0,
            ai_comment TEXT DEFAULT '',
            ai_result TEXT DEFAULT '',
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS practice_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            practice_type TEXT NOT NULL,
            question TEXT DEFAULT '',
            user_answer TEXT DEFAULT '',
            correct TEXT DEFAULT '',
            analysis TEXT DEFAULT '',
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS wrong_questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            question_type TEXT NOT NULL,
            source_type TEXT DEFAULT '',
            question TEXT NOT NULL,
            my_answer TEXT DEFAULT '',
            correct_answer TEXT DEFAULT '',
            analysis TEXT DEFAULT '',
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        CREATE TABLE IF NOT EXISTS system_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            action TEXT NOT NULL,
            detail TEXT DEFAULT '',
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        /* ============ 创新功能表 ============ */

        /* 识图背单词 / 生词本：收集来自拍照识别、手动添加、词库查询的单词 */
        CREATE TABLE IF NOT EXISTS vocab_cards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            word TEXT NOT NULL,
            meaning TEXT DEFAULT '',
            example TEXT DEFAULT '',
            phonetic TEXT DEFAULT '',
            source TEXT DEFAULT 'manual',       -- image / manual / library
            image_path TEXT DEFAULT '',
            mastery INTEGER DEFAULT 0,          -- 掌握度 0-5，由复习表现驱动
            review_count INTEGER DEFAULT 0,
            next_review TEXT DEFAULT (date('now','localtime')),
            create_time TEXT DEFAULT (datetime('now','localtime')),
            UNIQUE(user_id, word)
        );

        /* 每日打卡：记录学习日期、时长与活动类型 */
        CREATE TABLE IF NOT EXISTS checkins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            checkin_date TEXT NOT NULL,
            minutes INTEGER DEFAULT 0,
            activities TEXT DEFAULT '',
            create_time TEXT DEFAULT (datetime('now','localtime')),
            UNIQUE(user_id, checkin_date)
        );

        /* 成就定义（系统级） */
        CREATE TABLE IF NOT EXISTS achievement_defs (
            code TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT DEFAULT '',
            icon TEXT DEFAULT '',
            condition_type TEXT NOT NULL,
            condition_value INTEGER DEFAULT 1
        );

        /* 用户已获得成就 */
        CREATE TABLE IF NOT EXISTS user_achievements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            achievement_code TEXT NOT NULL,
            create_time TEXT DEFAULT (datetime('now','localtime')),
            UNIQUE(user_id, achievement_code)
        );

        /* 游戏分数：单词消消乐 / 听音选词 / 看图猜词 */
        CREATE TABLE IF NOT EXISTS game_scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            game_type TEXT NOT NULL,
            score INTEGER NOT NULL,
            detail TEXT DEFAULT '',
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        /* 艾宾浩斯复习计划：每张生词卡按 1/2/4/7/15 天间隔生成复习任务 */
        CREATE TABLE IF NOT EXISTS review_plan (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            card_id INTEGER NOT NULL,
            stage INTEGER DEFAULT 0,
            due_date TEXT NOT NULL,
            status TEXT DEFAULT 'pending',       -- pending / done
            create_time TEXT DEFAULT (datetime('now','localtime'))
        );

        /* 背单词进度：记录用户在系统词库中对每个词的掌握状态 */
        CREATE TABLE IF NOT EXISTS learn_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            word TEXT NOT NULL,
            familiar INTEGER DEFAULT 0,         -- 0=待学/不认识，1=认识
            review_count INTEGER DEFAULT 0,
            last_review TEXT DEFAULT (date('now','localtime')),
            UNIQUE(user_id, word)
        );

        /* 每日学习统计：为学习报告折线图提供数据 */
        CREATE TABLE IF NOT EXISTS daily_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            stat_date TEXT NOT NULL,
            words INTEGER DEFAULT 0,
            sentences INTEGER DEFAULT 0,
            conversations INTEGER DEFAULT 0,
            essays INTEGER DEFAULT 0,
            practices INTEGER DEFAULT 0,
            minutes INTEGER DEFAULT 0,
            UNIQUE(user_id, stat_date)
        );
        """
    )

    # ---------- 预置账号（密码 123456） ----------
    hashed = hashlib.sha256("123456".encode()).hexdigest()
    exist = cur.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if exist == 0:
        cur.executemany(
            "INSERT INTO users (username, password, role, real_name, grade, english_level, avatar) VALUES (?,?,?,?,?,?,?)",
            [
                ("student", hashed, "student", "啦啦啦", "软件工程2401班", "六级", "🧑‍🎓"),
                ("teacher", hashed, "teacher", "张老师", "软件工程系", "", "👩‍🏫"),
                ("admin", hashed, "admin", "系统管理员", "", "", "🛠️"),
            ],
        )

    # ---------- 预置示例错题 ----------
    cnt = cur.execute("SELECT COUNT(*) FROM wrong_questions").fetchone()[0]
    if cnt == 0:
        stu = cur.execute("SELECT id FROM users WHERE username='student'").fetchone()
        sid = stu["id"]
        samples = [
            ("语法", "speech", "I go to school yesterday.",
             "I go to school yesterday.", "I went to school yesterday.",
             "过去时间应使用过去时，go 的过去式为 went，同时注意 yesterday 是明显的时间标志。"),
            ("词汇", "practice", "The weather is very ___ today. (sun / sunny)",
             "sun", "sunny", "sunny 是形容词，用来修饰天气；sun 是名词，不能直接作表语。"),
            ("写作", "essay", "My favorite season",
             "I like autumn because the weather is good.",
             "I like autumn because the weather is pleasant and the scenery is beautiful.",
             "good 过于笼统，可用 pleasant / mild 等更精确的词；适当补充细节使内容更充实。"),
            ("口语", "speech", "I very like English.",
             "I very like English.", "I like English very much.",
             "very 不能直接修饰动词 like，程度副词应放在句末：like ... very much。"),
            ("阅读", "practice", "The main idea of the passage is about ___.",
             "Weather changes in the north", "The benefits of regular exercise",
             "文章主旨句出现在首段末句，讲述的是定期锻炼的益处，需抓住主题句而非细节。"),
        ]
        cur.executemany(
            "INSERT INTO wrong_questions (user_id, question_type, source_type, question, my_answer, correct_answer, analysis) VALUES (?,?,?,?,?,?,?)",
            [(sid, t, s, q, a, c, an) for t, s, q, a, c, an in samples],
        )

    # ---------- 预置成就定义 ----------
    ach_cnt = cur.execute("SELECT COUNT(*) FROM achievement_defs").fetchone()[0]
    if ach_cnt == 0:
        achievements = [
            ("first_chat", "初出茅庐", "完成第一次 AI 口语对话", "🎙️", "chat", 1),
            ("chat_10", "对话达人", "累计完成 10 次口语对话", "💬", "chat", 10),
            ("essay_1", "妙笔生花", "完成第一次作文批改", "✍️", "essay", 1),
            ("words_20", "词汇收藏家", "生词本收录 20 个单词", "📚", "vocab", 20),
            ("streak_3", "持之以恒", "连续打卡 3 天", "🔥", "streak", 3),
            ("streak_7", "学习标兵", "连续打卡 7 天", "🏅", "streak", 7),
            ("game_100", "游戏高手", "单词游戏单局得分达到 100", "🎮", "game", 100),
            ("review_10", "温故知新", "完成 10 次复习任务", "🔁", "review", 10),
        ]
        cur.executemany(
            "INSERT INTO achievement_defs (code, name, description, icon, condition_type, condition_value) VALUES (?,?,?,?,?,?)",
            achievements,
        )

    # ---------- 预置 student 的示例生词卡与打卡（便于演示） ----------
    stu = cur.execute("SELECT id FROM users WHERE username='student'").fetchone()
    if stu:
        sid = stu["id"]
        vcnt = cur.execute("SELECT COUNT(*) FROM vocab_cards WHERE user_id=?", (sid,)).fetchone()[0]
        if vcnt == 0:
            cards = [
                ("beneficial", "有益的，有利的", "Reading is beneficial to your mind.", "manual"),
                ("significant", "重要的，显著的", "There is a significant difference between the two.", "image"),
                ("pleasant", "令人愉快的", "We had a pleasant evening by the lake.", "image"),
                ("persistence", "坚持，毅力", "Persistence is the key to success.", "manual"),
            ]
            cur.executemany(
                "INSERT INTO vocab_cards (user_id, word, meaning, example, source, mastery) VALUES (?,?,?,?,?,?)",
                [(sid, w, m, e, s, 1) for w, m, e, s in cards],
            )
        ccnt = cur.execute("SELECT COUNT(*) FROM checkins WHERE user_id=?", (sid,)).fetchone()[0]
        if ccnt == 0:
            cur.execute(
                "INSERT OR IGNORE INTO checkins (user_id, checkin_date, minutes, activities) VALUES (?,date('now','localtime','-1 day'),30,'口语陪练')",
                (sid,),
            )
            cur.execute(
                "INSERT OR IGNORE INTO checkins (user_id, checkin_date, minutes, activities) VALUES (?,date('now','localtime'),25,'单词训练,作文批改')",
                (sid,),
            )

    conn.commit()
    conn.close()


def log_action(user_id, action, detail=""):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO system_logs (user_id, action, detail) VALUES (?,?,?)",
        (user_id, action, detail),
    )
    conn.commit()
    conn.close()


def bump_daily_stat(user_id, field, amount=1, minutes=0):
    """累加当日学习统计（供学习报告使用）。field 限定在安全列名内。"""
    allowed = {"words", "sentences", "conversations", "essays", "practices", "minutes"}
    if field not in allowed or amount <= 0:
        return
    conn = get_conn()
    conn.execute(
        "INSERT OR IGNORE INTO daily_stats (user_id, stat_date) VALUES (?, date('now','localtime'))",
        (user_id,),
    )
    conn.execute(
        f"UPDATE daily_stats SET {field} = {field} + ?, minutes = minutes + ? "
        "WHERE user_id=? AND stat_date=date('now','localtime')",
        (amount, minutes, user_id),
    )
    conn.commit()
    conn.close()
