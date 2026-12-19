"""单词游戏与艾宾浩斯智能复习模块（创新功能）。"""
from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.database import get_conn, log_action, bump_daily_stat
from app.deps import get_current_user
from app.ai_engine import game_question

router = APIRouter(prefix="/api/game", tags=["单词游戏与复习"])

GAME_TYPES = ("choice", "reverse", "spell")


@router.get("/types")
def game_types():
    return {"ok": True, "types": [
        {"code": "choice", "name": "看义选词", "icon": "🔤", "desc": "根据中文释义选出正确单词"},
        {"code": "reverse", "name": "看词选义", "icon": "🔁", "desc": "根据英文单词选出正确释义"},
        {"code": "spell", "name": "字母拼写", "icon": "🧩", "desc": "拖拽字母拼出正确单词"},
    ]}


@router.get("/question")
def question(game_type: str = "choice", exclude: str = "", user: dict = Depends(get_current_user)):
    """获取一道游戏题目。exclude 为已出现的单词，逗号分隔，避免短周期内重复。"""
    if game_type not in GAME_TYPES:
        game_type = "choice"
    q = game_question(game_type, [w for w in exclude.split(",") if w])
    return {"ok": True, "question": q}


class GameSubmitReq(BaseModel):
    game_type: str
    word: str
    answer: str
    correct: bool
    duration: int = 0   # 本题用时（秒）


@router.post("/submit")
def submit(req: GameSubmitReq, user: dict = Depends(get_current_user)):
    """提交单题结果；回合结束后由 /round 接口统一计分。"""
    bump_daily_stat(user["id"], "words", 1)
    return {"ok": True, "correct": req.correct}


class RoundReq(BaseModel):
    game_type: str
    score: int
    total: int
    correct_count: int


@router.post("/round")
def finish_round(req: RoundReq, user: dict = Depends(get_current_user)):
    """保存一局游戏成绩，用于排行榜与个人最佳记录。"""
    conn = get_conn()
    conn.execute(
        "INSERT INTO game_scores (user_id, game_type, score, detail) VALUES (?,?,?,?)",
        (user["id"], req.game_type, req.score,
         f"答对 {req.correct_count}/{req.total} 题"),
    )
    conn.commit()
    conn.close()
    bump_daily_stat(user["id"], "minutes", max(1, req.total // 2))
    log_action(user["id"], "单词游戏", f"{req.game_type} 得分 {req.score}")
    return {"ok": True, "message": "成绩已记录"}


@router.get("/leaderboard")
def leaderboard(game_type: str = "", limit: int = 20):
    """游戏排行榜：按各用户最高分排序。"""
    conn = get_conn()
    if game_type:
        rows = conn.execute(
            "SELECT u.id, u.real_name, u.username, u.avatar, MAX(g.score) AS best, COUNT(*) AS plays "
            "FROM game_scores g JOIN users u ON u.id=g.user_id "
            "WHERE g.game_type=? GROUP BY u.id ORDER BY best DESC LIMIT ?",
            (game_type, limit),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT u.id, u.real_name, u.username, u.avatar, MAX(g.score) AS best, COUNT(*) AS plays "
            "FROM game_scores g JOIN users u ON u.id=g.user_id "
            "GROUP BY u.id ORDER BY best DESC LIMIT ?",
            (limit,),
        ).fetchall()
    conn.close()
    return {"ok": True, "list": [dict(r) for r in rows]}


@router.get("/mybest")
def mybest(user: dict = Depends(get_current_user)):
    conn = get_conn()
    rows = conn.execute(
        "SELECT game_type, MAX(score) AS best, COUNT(*) AS plays FROM game_scores "
        "WHERE user_id=? GROUP BY game_type", (user["id"],)
    ).fetchall()
    conn.close()
    return {"ok": True, "list": [dict(r) for r in rows]}


# ---------- 艾宾浩斯复习 ----------

@router.get("/review/due", include_in_schema=True)
def review_due(user: dict = Depends(get_current_user)):
    """今日待复习单词（到期复习计划 + 对应生词卡信息）。"""
    conn = get_conn()
    rows = conn.execute(
        "SELECT p.id AS plan_id, p.stage, p.due_date, c.* "
        "FROM review_plan p JOIN vocab_cards c ON c.id=p.card_id "
        "WHERE p.user_id=? AND p.status='pending' AND date(p.due_date)<=date('now','localtime') "
        "ORDER BY p.due_date LIMIT 50",
        (user["id"],),
    ).fetchall()
    conn.close()
    return {"ok": True, "cards": [dict(r) for r in rows], "count": len(rows)}


@router.get("/review/stats")
def review_stats(user: dict = Depends(get_current_user)):
    conn = get_conn()
    total = conn.execute(
        "SELECT COUNT(*) AS c FROM vocab_cards WHERE user_id=?", (user["id"],)
    ).fetchone()["c"]
    mastered = conn.execute(
        "SELECT COUNT(*) AS c FROM vocab_cards WHERE user_id=? AND mastery>=4", (user["id"],)
    ).fetchone()["c"]
    due = conn.execute(
        "SELECT COUNT(*) AS c FROM review_plan WHERE user_id=? AND status='pending' "
        "AND date(due_date)<=date('now','localtime')", (user["id"],)
    ).fetchone()["c"]
    conn.close()
    return {"ok": True, "total": total, "mastered": mastered, "due": due}
