"""错题本模块：列表、按类型筛选、新增、删除、统计。"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from app.database import get_conn, log_action
from app.deps import get_current_user

router = APIRouter(prefix="/api/wrong", tags=["错题本"])

TYPES = ["语法", "词汇", "写作", "口语", "阅读", "翻译"]


@router.get("/types")
def types():
    return {"ok": True, "types": TYPES}


@router.get("/list")
def list_wrong(question_type: str = "", user: dict = Depends(get_current_user)):
    conn = get_conn()
    if question_type:
        rows = conn.execute(
            "SELECT * FROM wrong_questions WHERE user_id=? AND question_type=? ORDER BY id DESC",
            (user["id"], question_type),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM wrong_questions WHERE user_id=? ORDER BY id DESC",
            (user["id"],),
        ).fetchall()
    conn.close()
    return {"ok": True, "questions": [dict(r) for r in rows]}


class WrongReq(BaseModel):
    question_type: str = "语法"
    source_type: str = "manual"
    question: str = Field(min_length=1)
    my_answer: str = ""
    correct_answer: str = ""
    analysis: str = ""


@router.post("/add")
def add_wrong(req: WrongReq, user: dict = Depends(get_current_user)):
    conn = get_conn()
    conn.execute(
        "INSERT INTO wrong_questions (user_id, question_type, source_type, question, my_answer, correct_answer, analysis) VALUES (?,?,?,?,?,?,?)",
        (user["id"], req.question_type, req.source_type, req.question, req.my_answer, req.correct_answer, req.analysis),
    )
    conn.commit()
    conn.close()
    log_action(user["id"], "手动加入错题", f"类型：{req.question_type}")
    return {"ok": True, "message": "已加入错题本"}


@router.delete("/{wrong_id}")
def delete_wrong(wrong_id: int, user: dict = Depends(get_current_user)):
    conn = get_conn()
    cur = conn.execute(
        "DELETE FROM wrong_questions WHERE id=? AND user_id=?", (wrong_id, user["id"])
    )
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="错题不存在")
    log_action(user["id"], "删除错题", f"错题{wrong_id}")
    return {"ok": True, "message": "已删除"}


@router.get("/stats")
def stats(user: dict = Depends(get_current_user)):
    conn = get_conn()
    rows = conn.execute(
        "SELECT question_type, COUNT(*) AS cnt FROM wrong_questions WHERE user_id=? GROUP BY question_type",
        (user["id"],),
    ).fetchall()
    total = conn.execute(
        "SELECT COUNT(*) AS c FROM wrong_questions WHERE user_id=?", (user["id"],)
    ).fetchone()["c"]
    conn.close()
    return {"ok": True, "total": total, "by_type": [dict(r) for r in rows]}
