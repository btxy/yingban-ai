"""识图背单词模块（创新功能）。

设计思路：
- 移动端通过 Capacitor 相机插件拍照/选图，上传到本模块保存；
- 文字识别采用「端侧优先」策略：App 端可使用系统 OCR（Android ML Kit /
  iOS Vision）或浏览器 TextDetector 提取文字，将文本传给 /extract 接口；
  若设备不支持 OCR，用户也可手动输入图片中的文字，功能不会中断；
- 后端负责文本清洗、词库匹配、音标补全，并生成可收藏的生词卡。
  这种「端侧识别 + 云端语义处理」的架构兼顾了离线可用性与识别准确率。
"""
import os
import uuid
import datetime

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from pydantic import BaseModel, Field

from app.database import get_conn, log_action, UPLOAD_DIR, bump_daily_stat
from app.deps import get_current_user
from app.ai_engine import extract_words_from_text, PHONETICS, WORD_BANK

router = APIRouter(prefix="/api/vision", tags=["识图背单词"])

ALLOWED_EXT = {".jpg", ".jpeg", ".png", ".webp"}
MAX_SIZE = 8 * 1024 * 1024  # 8MB


@router.post("/upload")
async def upload_image(file: UploadFile = File(...), user: dict = Depends(get_current_user)):
    """上传图片，返回可访问的图片 URL（供识图与看图猜词使用）。"""
    ext = os.path.splitext(file.filename or "")[1].lower()
    if ext not in ALLOWED_EXT:
        raise HTTPException(status_code=400, detail="仅支持 jpg / png / webp 图片")
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    name = f"{user['id']}_{uuid.uuid4().hex[:12]}{ext}"
    path = os.path.join(UPLOAD_DIR, name)
    content = await file.read()
    if len(content) > MAX_SIZE:
        raise HTTPException(status_code=400, detail="图片不能超过 8MB")
    with open(path, "wb") as f:
        f.write(content)
    return {"ok": True, "url": f"/uploads/{name}", "filename": name}


class ExtractReq(BaseModel):
    text: str = Field(default="", max_length=4000)
    image_url: str = ""


@router.post("/extract")
def extract_words(req: ExtractReq, user: dict = Depends(get_current_user)):
    """从 OCR 文本中提取候选单词，并生成生词卡建议。"""
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="未获取到文字，请手动输入图片中的英文内容")
    words = extract_words_from_text(req.text)
    if not words:
        raise HTTPException(status_code=400, detail="未识别到可学习的英文单词，请更换图片或手动输入")
    log_action(user["id"], "识图提取单词", f"识别 {len(words)} 个候选词")
    return {
        "ok": True,
        "source_text": req.text[:500],
        "image_url": req.image_url,
        "words": words,
        "tip": "点击单词卡片可加入生词本，加入后自动进入艾宾浩斯复习计划。",
    }


@router.get("/wordbank")
def wordbank(keyword: str = "", limit: int = 30):
    """按关键词查询内置词库（用于手动搜词补充生词本）。"""
    limit = max(1, min(limit, 100))
    items = []
    kw = keyword.strip().lower()
    for w, (meaning, example) in WORD_BANK.items():
        if kw and kw not in w and kw not in meaning:
            continue
        items.append({
            "word": w, "meaning": meaning, "example": example,
            "phonetic": PHONETICS.get(w, ""),
        })
    return {"ok": True, "words": items[:limit], "total": len(items)}


class AddVocabReq(BaseModel):
    word: str = Field(min_length=1, max_length=60)
    meaning: str = ""
    example: str = ""
    phonetic: str = ""
    source: str = "manual"
    image_url: str = ""


@router.post("/vocab/add")
def add_vocab(req: AddVocabReq, user: dict = Depends(get_current_user)):
    """将单词加入生词本（幂等：已存在则更新来源信息）。"""
    word = req.word.strip().lower()
    conn = get_conn()
    exist = conn.execute(
        "SELECT id FROM vocab_cards WHERE user_id=? AND word=?", (user["id"], word)
    ).fetchone()
    if exist:
        conn.execute(
            "UPDATE vocab_cards SET source=?, image_path=? WHERE id=?",
            (req.source, req.image_url, exist["id"]),
        )
        cid = exist["id"]
        created = False
    else:
        meaning, example = req.meaning, req.example
        if word in WORD_BANK and not meaning:
            meaning, example = WORD_BANK[word]
        cur = conn.execute(
            "INSERT INTO vocab_cards (user_id, word, meaning, example, phonetic, source, image_path) "
            "VALUES (?,?,?,?,?,?,?)",
            (user["id"], word, meaning, example, req.phonetic or PHONETICS.get(word, ""),
             req.source, req.image_url),
        )
        cid = cur.lastrowid
        created = True
        # 自动生成艾宾浩斯复习计划（首个任务为明天）
        due = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()
        conn.execute(
            "INSERT INTO review_plan (user_id, card_id, stage, due_date) VALUES (?,?,0,?)",
            (user["id"], cid, due),
        )
    conn.commit()
    conn.close()
    bump_daily_stat(user["id"], "words", 1)
    log_action(user["id"], "加入生词本", f"单词：{word}")
    return {"ok": True, "card_id": cid, "created": created, "message": "已加入生词本"}


@router.get("/vocab/list")
def vocab_list(user: dict = Depends(get_current_user)):
    """生词本列表（按掌握度、最近添加排序）。"""
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM vocab_cards WHERE user_id=? ORDER BY mastery ASC, id DESC",
        (user["id"],),
    ).fetchall()
    conn.close()
    return {"ok": True, "cards": [dict(r) for r in rows]}


class MasteryReq(BaseModel):
    known: bool  # True=认识，掌握度+1；False=不认识，重置为0


@router.post("/vocab/{card_id}/review")
def review_card(card_id: int, req: MasteryReq, user: dict = Depends(get_current_user)):
    """复习一张生词卡：更新掌握度并推进艾宾浩斯下次复习日期。"""
    from app.ai_engine import review_intervals
    conn = get_conn()
    card = conn.execute(
        "SELECT * FROM vocab_cards WHERE id=? AND user_id=?", (card_id, user["id"])
    ).fetchone()
    if not card:
        conn.close()
        raise HTTPException(status_code=404, detail="生词卡不存在")
    stage = card["mastery"] + 1 if req.known else 0
    stage = min(stage, 5)
    intervals = review_intervals()
    days = intervals[min(stage - 1, len(intervals) - 1)] if stage > 0 else 1
    due = (datetime.date.today() + datetime.timedelta(days=days)).isoformat()
    conn.execute(
        "UPDATE vocab_cards SET mastery=?, review_count=review_count+1, next_review=? WHERE id=?",
        (stage, due, card_id),
    )
    # 完成当前的复习任务
    conn.execute(
        "UPDATE review_plan SET status='done' WHERE user_id=? AND card_id=? AND status='pending' "
        "AND date(due_date)<=date('now','localtime')",
        (user["id"], card_id),
    )
    # 生成下一次任务（未掌握则明天再来）
    conn.execute(
        "INSERT INTO review_plan (user_id, card_id, stage, due_date) VALUES (?,?,?,?)",
        (user["id"], card_id, stage, due),
    )
    conn.commit()
    conn.close()
    bump_daily_stat(user["id"], "words", 1)
    return {"ok": True, "mastery": stage, "next_review": due,
            "message": "掌握度已更新，下次复习：" + due}


@router.delete("/vocab/{card_id}")
def delete_vocab(card_id: int, user: dict = Depends(get_current_user)):
    conn = get_conn()
    cur = conn.execute(
        "DELETE FROM vocab_cards WHERE id=? AND user_id=?", (card_id, user["id"])
    )
    conn.execute("DELETE FROM review_plan WHERE card_id=? AND user_id=?", (card_id, user["id"]))
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="生词卡不存在")
    return {"ok": True, "message": "已从生词本移除"}
