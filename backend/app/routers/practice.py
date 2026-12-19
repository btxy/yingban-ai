"""学习训练模块：单词例句、长难句解析、AI 阅读习题、单词/翻译训练。"""
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.database import get_conn, log_action, bump_daily_stat
from app.deps import get_current_user
from app.ai_engine import (
    word_explain,
    sentence_analyze,
    reading_generate,
    practice_word,
    practice_translate,
    WORD_BANK,
)

router = APIRouter(prefix="/api/practice", tags=["学习训练"])


@router.get("/word/random")
def random_word():
    """单词训练：随机出一道填空/释义题。"""
    return {"ok": True, "data": practice_word()}


@router.get("/word/translate")
def translate_task():
    """翻译训练题。"""
    return {"ok": True, "data": practice_translate()}


@router.get("/word/list")
def word_list():
    return {"ok": True, "words": [{"word": k, "meaning": v[0], "example": v[1]} for k, v in WORD_BANK.items()]}


@router.get("/word/explain")
def explain(word: str):
    return {"ok": True, "data": word_explain(word)}


@router.get("/sentence")
def sentence(text: str = ""):
    return {"ok": True, "data": sentence_analyze(text)}


@router.get("/reading")
def reading():
    return {"ok": True, "data": reading_generate()}


class SubmitReq(BaseModel):
    practice_type: str  # word / translate / reading
    question: str = ""
    user_answer: str = ""
    correct: str = ""
    analysis: str = ""


@router.post("/submit")
def submit(req: SubmitReq, user: dict = Depends(get_current_user)):
    """提交训练结果；答错自动归集到错题本。"""
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO practice_records (user_id, practice_type, question, user_answer, correct, analysis) VALUES (?,?,?,?,?,?)",
        (user["id"], req.practice_type, req.question, req.user_answer, req.correct, req.analysis),
    )
    # 答错且题目非空 → 自动加入错题本
    wrong = False
    if req.correct and req.user_answer.strip():
        if req.practice_type == "reading":
            # 阅读题为选项下标，比较答案
            wrong = str(req.user_answer).strip() != str(req.correct).strip()
        else:
            wrong = req.user_answer.strip().lower() != req.correct.strip().lower()
    if wrong:
        conn.execute(
            "INSERT INTO wrong_questions (user_id, question_type, source_type, question, my_answer, correct_answer, analysis) VALUES (?,?,?,?,?,?,?)",
            (
                user["id"],
                "阅读" if req.practice_type == "reading" else ("词汇" if req.practice_type == "word" else "翻译"),
                req.practice_type,
                req.question,
                req.user_answer,
                req.correct,
                req.analysis or "系统自动归集：本题回答有误，请对照正确答案复习。",
            ),
        )
    conn.commit()
    conn.close()
    log_action(user["id"], "学习训练", f"{req.practice_type} 训练，答错归集：{wrong}")
    bump_daily_stat(user["id"], "practices", 1, minutes=1)
    return {"ok": True, "wrong_added": wrong, "message": "训练已记录，答错已自动加入错题本" if wrong else "训练已记录"}


@router.get("/history")
def history(user: dict = Depends(get_current_user)):
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM practice_records WHERE user_id=? ORDER BY id DESC LIMIT 100",
        (user["id"],),
    ).fetchall()
    conn.close()
    return {"ok": True, "records": [dict(r) for r in rows]}
