"""背单词模块（创新功能）：基于系统大词库的卡片式学习。

与「识图背单词」的区别：
- 识图：从图片中识别生词 → 收藏 → 艾宾浩斯复习；
- 背单词：主动按词库（四六级/考研高频词）批量学习，翻卡记忆、认识/不认识标记，
  并可一键把不会的词加入生词本进入复习计划。

学习进度保存在 learn_progress 表，按用户维度记录每个词的熟悉度。
"""
import random

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.database import get_conn, log_action, bump_daily_stat
from app.deps import get_current_user
from app.ai_engine import WORD_BANK, PHONETICS

router = APIRouter(prefix="/api/learn", tags=["背单词"])

# 词库分级：按字母序切分为三组，模拟「基础 / 进阶 / 高阶」
# （真实项目中可按词频分级，此处用词长+字母段做稳定划分，保证每次结果一致）
_ALL_WORDS = sorted(WORD_BANK.keys())


def _level_words(level: str):
    if level == "basic":
        # 短词且常用，适合入门
        pool = [w for w in _ALL_WORDS if len(w) <= 6]
    elif level == "advanced":
        pool = [w for w in _ALL_WORDS if len(w) >= 10]
    else:  # intermediate 及默认
        pool = [w for w in _ALL_WORDS if 7 <= len(w) <= 9]
        if len(pool) < 100:
            pool = _ALL_WORDS
    return pool or _ALL_WORDS


@router.get("/levels")
def levels():
    """返回可选词库分级及各级别词数。"""
    return {
        "ok": True,
        "levels": [
            {"id": "basic", "name": "基础词汇", "desc": "短小高频词，适合入门", "count": len(_level_words("basic"))},
            {"id": "intermediate", "name": "进阶词汇", "desc": "四六级核心词", "count": len(_level_words("intermediate"))},
            {"id": "advanced", "name": "高阶词汇", "desc": "长难词与考研词", "count": len(_level_words("advanced"))},
        ],
        "total": len(WORD_BANK),
    }


class BatchReq(BaseModel):
    level: str = "intermediate"
    size: int = 10
    only_unfamiliar: bool = False
    offset: int = 0


@router.post("/batch")
def batch(req: BatchReq, user: dict = Depends(get_current_user)):
    """取一组学习卡片。only_unfamiliar=true 时优先取标记为「不认识」的词。"""
    size = max(1, min(req.size, 30))
    pool = _level_words(req.level)

    conn = get_conn()
    marked = {
        r["word"]: r["familiar"]
        for r in conn.execute(
            "SELECT word, familiar FROM learn_progress WHERE user_id=?", (user["id"],)
        ).fetchall()
    }
    conn.close()

    if req.only_unfamiliar:
        unf = [w for w in pool if marked.get(w, 0) == 0]
        pool = unf or pool

    start = max(0, req.offset) % max(1, len(pool))
    ordered = pool[start:] + pool[:start]
    picked = random.sample(ordered, min(size, len(ordered)))

    cards = []
    for w in picked:
        meaning, example = WORD_BANK.get(w, ("（暂无释义）", ""))
        cards.append({
            "word": w,
            "meaning": meaning,
            "example": example,
            "phonetic": PHONETICS.get(w, ""),
            "familiar": marked.get(w, 0),
        })
    return {"ok": True, "cards": cards, "pool_size": len(pool)}


class MarkReq(BaseModel):
    word: str
    familiar: bool


@router.post("/mark")
def mark(req: MarkReq, user: dict = Depends(get_current_user)):
    """标记某个词「认识 / 不认识」，更新学习进度并记入当日统计。"""
    word = req.word.strip().lower()
    if word not in WORD_BANK:
        return {"ok": False, "message": "该词不在系统词库中"}
    conn = get_conn()
    conn.execute(
        "INSERT INTO learn_progress (user_id, word, familiar, review_count, last_review) "
        "VALUES (?,?,?,1,date('now','localtime')) "
        "ON CONFLICT(user_id, word) DO UPDATE SET "
        "familiar=excluded.familiar, review_count=learn_progress.review_count+1, "
        "last_review=excluded.last_review",
        (user["id"], word, 1 if req.familiar else 0),
    )
    conn.commit()
    conn.close()
    bump_daily_stat(user["id"], "words", 1)
    log_action(user["id"], "背单词", f"{word} 标记为{'认识' if req.familiar else '不认识'}")
    return {"ok": True, "word": word, "familiar": req.familiar}


class AddReq(BaseModel):
    word: str


@router.post("/add-to-vocab")
def add_to_vocab(req: AddReq, user: dict = Depends(get_current_user)):
    """把词库中的词一键加入个人生词本（幂等），供后续艾宾浩斯复习。"""
    import datetime
    word = req.word.strip().lower()
    if word not in WORD_BANK:
        return {"ok": False, "message": "该词不在系统词库中"}
    meaning, example = WORD_BANK[word]
    conn = get_conn()
    exist = conn.execute(
        "SELECT id FROM vocab_cards WHERE user_id=? AND word=?", (user["id"], word)
    ).fetchone()
    if exist:
        conn.close()
        return {"ok": True, "created": False, "message": "该词已在生词本中"}
    cur = conn.execute(
        "INSERT INTO vocab_cards (user_id, word, meaning, example, phonetic, source) "
        "VALUES (?,?,?,?,?, 'library')",
        (user["id"], word, meaning, example, PHONETICS.get(word, "")),
    )
    due = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()
    conn.execute(
        "INSERT INTO review_plan (user_id, card_id, stage, due_date) VALUES (?,?,0,?)",
        (user["id"], cur.lastrowid, due),
    )
    conn.commit()
    conn.close()
    bump_daily_stat(user["id"], "words", 1)
    return {"ok": True, "created": True, "message": "已加入生词本并安排复习"}


@router.get("/stats")
def stats(user: dict = Depends(get_current_user)):
    """背单词学习统计：已学词数、认识词数、待巩固词数。"""
    conn = get_conn()
    rows = conn.execute(
        "SELECT familiar, COUNT(*) AS c FROM learn_progress WHERE user_id=? GROUP BY familiar",
        (user["id"],),
    ).fetchall()
    conn.close()
    familiar = sum(r["c"] for r in rows if r["familiar"] == 1)
    unknown = sum(r["c"] for r in rows if r["familiar"] == 0)
    return {
        "ok": True,
        "learned": familiar + unknown,
        "familiar": familiar,
        "unknown": unknown,
        "bank_total": len(WORD_BANK),
    }
