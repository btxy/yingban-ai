"""口语陪练模块：会话管理、AI 对话与学习反馈、历史回看。"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from app.database import get_conn, log_action, bump_daily_stat
from app.deps import get_current_user
from app.ai_engine import chat_ai, SCENES
from app.routers.gamify import check_achievements

router = APIRouter(prefix="/api/speech", tags=["口语陪练"])


class ChatReq(BaseModel):
    conversation_id: int | None = None
    scene: str = "日常对话"
    message: str = Field(min_length=1, max_length=500)


@router.get("/scenes")
def scenes():
    return {"ok": True, "scenes": SCENES}


@router.get("/conversations")
def list_conversations(user: dict = Depends(get_current_user)):
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM speech_conversations WHERE user_id=? ORDER BY id DESC",
        (user["id"],),
    ).fetchall()
    conn.close()
    return {"ok": True, "conversations": [dict(r) for r in rows]}


@router.post("/conversations")
def new_conversation(scene: str = "日常对话", user: dict = Depends(get_current_user)):
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO speech_conversations (user_id, scene, title) VALUES (?,?,?)",
        (user["id"], scene, f"{scene}会话"),
    )
    conn.commit()
    cid = cur.lastrowid
    conn.close()
    log_action(user["id"], "新建口语会话", f"场景：{scene}")
    return {"ok": True, "conversation_id": cid}


@router.get("/messages/{conversation_id}")
def get_messages(conversation_id: int, user: dict = Depends(get_current_user)):
    conn = get_conn()
    conv = conn.execute(
        "SELECT * FROM speech_conversations WHERE id=? AND user_id=?",
        (conversation_id, user["id"]),
    ).fetchone()
    if not conv:
        conn.close()
        raise HTTPException(status_code=404, detail="会话不存在")
    rows = conn.execute(
        "SELECT * FROM speech_messages WHERE conversation_id=? ORDER BY id",
        (conversation_id,),
    ).fetchall()
    conn.close()
    return {"ok": True, "conversation": dict(conv), "messages": [dict(r) for r in rows]}


@router.post("/chat")
def chat(req: ChatReq, user: dict = Depends(get_current_user)):
    conn = get_conn()
    # 复用或新建会话
    cid = req.conversation_id
    if cid:
        conv = conn.execute(
            "SELECT * FROM speech_conversations WHERE id=? AND user_id=?",
            (cid, user["id"]),
        ).fetchone()
        if not conv:
            conn.close()
            raise HTTPException(status_code=404, detail="会话不存在")
    else:
        cur = conn.execute(
            "INSERT INTO speech_conversations (user_id, scene, title) VALUES (?,?,?)",
            (user["id"], req.scene, f"{req.scene}会话"),
        )
        cid = cur.lastrowid

    # 调用 AI 引擎（真实 LLM 优先，本地兜底）
    result = chat_ai(req.scene, req.message)

    conn.execute(
        "INSERT INTO speech_messages (conversation_id, role, content) VALUES (?,?,?)",
        (cid, "user", req.message),
    )
    conn.execute(
        "INSERT INTO speech_messages (conversation_id, role, content, feedback) VALUES (?,?,?,?)",
        (cid, "assistant", result["reply"], result["feedback"]),
    )
    conn.commit()
    conn.close()
    log_action(user["id"], "口语对话", f"会话{cid}，用户发送：{req.message[:20]}")
    bump_daily_stat(user["id"], "conversations", 1, minutes=2)
    new_achievements = check_achievements(user["id"])
    return {
        "ok": True, "conversation_id": cid,
        "reply": result["reply"], "feedback": result["feedback"],
        "new_achievements": new_achievements,
    }
