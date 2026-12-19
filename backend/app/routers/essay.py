"""作文批改模块：提交批改、历史记录。"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from app.database import get_conn, log_action, bump_daily_stat
from app.deps import get_current_user
from app.ai_engine import essay_review, essay_types
from app.routers.gamify import check_achievements

router = APIRouter(prefix="/api/essay", tags=["作文批改"])


class EssayReq(BaseModel):
    essay_type: str = "议论文"
    content: str = Field(min_length=10, max_length=3000)


@router.get("/types")
def types():
    return {"ok": True, "types": essay_types()}


@router.post("/review")
def review(req: EssayReq, user: dict = Depends(get_current_user)):
    result = essay_review(req.essay_type, req.content)
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO essays (user_id, essay_type, content, score, ai_comment, ai_result) VALUES (?,?,?,?,?,?)",
        (
            user["id"],
            req.essay_type,
            req.content,
            result["score"],
            result["comment"] + "\n【词汇升级】" + result["upgrade_tip"],
            result["rewrite"],
        ),
    )
    conn.commit()
    conn.close()
    log_action(user["id"], "作文批改", f"类型：{req.essay_type}，得分 {result['score']}")
    bump_daily_stat(user["id"], "essays", 1, minutes=3)
    new_achievements = check_achievements(user["id"])
    return {
        "ok": True,
        "new_achievements": new_achievements,
        "essay_id": cur.lastrowid,
        "score": result["score"],
        "word_count": result.get("word_count", 0),
        "comment": result["comment"],
        "upgrade_tip": result["upgrade_tip"],
        "rewrite": result["rewrite"],
    }


@router.get("/history")
def history(user: dict = Depends(get_current_user)):
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM essays WHERE user_id=? ORDER BY id DESC LIMIT 100",
        (user["id"],),
    ).fetchall()
    conn.close()
    return {"ok": True, "essays": [dict(r) for r in rows]}


@router.get("/{essay_id}")
def detail(essay_id: int, user: dict = Depends(get_current_user)):
    conn = get_conn()
    row = conn.execute(
        "SELECT * FROM essays WHERE id=? AND user_id=?",
        (essay_id, user["id"]),
    ).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="记录不存在")
    return {"ok": True, "essay": dict(row)}
