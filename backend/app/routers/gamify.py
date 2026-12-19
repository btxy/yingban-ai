"""学习激励模块：每日打卡、成就徽章、学习报告（创新功能）。"""
import datetime

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.database import get_conn, log_action
from app.deps import get_current_user

router = APIRouter(prefix="/api/gamify", tags=["学习激励与报告"])


# ---------- 内部工具 ----------

def _streak_days(conn, user_id):
    """计算连续打卡天数（含今天或昨天起算）。"""
    rows = conn.execute(
        "SELECT checkin_date FROM checkins WHERE user_id=? ORDER BY checkin_date DESC LIMIT 60",
        (user_id,),
    ).fetchall()
    dates = {datetime.date.fromisoformat(r["checkin_date"]) for r in rows}
    today = datetime.date.today()
    cursor = today if today in dates else today - datetime.timedelta(days=1)
    streak = 0
    while cursor in dates:
        streak += 1
        cursor -= datetime.timedelta(days=1)
    return streak


def check_achievements(user_id):
    """根据当前学习数据自动授予成就，返回本次新解锁的成就列表。"""
    conn = get_conn()
    defs = conn.execute("SELECT * FROM achievement_defs").fetchall()
    counts = {
        "chat": conn.execute(
            "SELECT COUNT(*) AS c FROM speech_messages WHERE role='user' AND conversation_id "
            "IN (SELECT id FROM speech_conversations WHERE user_id=?)", (user_id,)
        ).fetchone()["c"],
        "essay": conn.execute(
            "SELECT COUNT(*) AS c FROM essays WHERE user_id=?", (user_id,)
        ).fetchone()["c"],
        "vocab": conn.execute(
            "SELECT COUNT(*) AS c FROM vocab_cards WHERE user_id=?", (user_id,)
        ).fetchone()["c"],
        "streak": _streak_days(conn, user_id),
        "game": conn.execute(
            "SELECT MAX(score) AS c FROM game_scores WHERE user_id=?", (user_id,)
        ).fetchone()["c"] or 0,
        "review": conn.execute(
            "SELECT COUNT(*) AS c FROM review_plan WHERE user_id=? AND status='done'", (user_id,)
        ).fetchone()["c"],
    }
    new = []
    for d in defs:
        value = counts.get(d["condition_type"], 0)
        if value >= d["condition_value"]:
            try:
                conn.execute(
                    "INSERT INTO user_achievements (user_id, achievement_code) VALUES (?,?)",
                    (user_id, d["code"]),
                )
                new.append({"code": d["code"], "name": d["name"], "icon": d["icon"],
                            "description": d["description"]})
            except Exception:
                pass  # 已获得，UNIQUE 约束忽略
    conn.commit()
    conn.close()
    return new


# ---------- 打卡 ----------

class CheckinReq(BaseModel):
    minutes: int = 0
    activities: str = ""


@router.post("/checkin")
def checkin(req: CheckinReq, user: dict = Depends(get_current_user)):
    """今日打卡（幂等：同一天再次打卡累加时长）。"""
    conn = get_conn()
    conn.execute(
        "INSERT INTO checkins (user_id, checkin_date, minutes, activities) "
        "VALUES (?,date('now','localtime'),?,?) "
        "ON CONFLICT(user_id, checkin_date) DO UPDATE SET "
        "minutes=minutes+excluded.minutes, activities=excluded.activities",
        (user["id"], max(0, min(req.minutes, 600)), req.activities[:200]),
    )
    conn.commit()
    conn.close()
    log_action(user["id"], "每日打卡", f"学习 {req.minutes} 分钟")
    new_achievements = check_achievements(user["id"])
    return {"ok": True, "message": "打卡成功，继续保持！", "new_achievements": new_achievements}


@router.get("/checkin/status")
def checkin_status(user: dict = Depends(get_current_user)):
    """打卡状态：今日是否打卡、连续天数、最近 30 天日历。"""
    conn = get_conn()
    rows = conn.execute(
        "SELECT checkin_date, minutes, activities FROM checkins WHERE user_id=? "
        "ORDER BY checkin_date DESC LIMIT 30", (user["id"],)
    ).fetchall()
    today = datetime.date.today().isoformat()
    checked_today = any(r["checkin_date"] == today for r in rows)
    streak = _streak_days(conn, user["id"])
    total = conn.execute(
        "SELECT COUNT(*) AS c FROM checkins WHERE user_id=?", (user["id"],)
    ).fetchone()["c"]
    conn.close()
    calendar = [{"date": r["checkin_date"], "minutes": r["minutes"],
                 "activities": r["activities"]} for r in rows]
    return {"ok": True, "checked_today": checked_today, "streak": streak,
            "total_days": total, "calendar": calendar}


# ---------- 成就 ----------

@router.get("/achievements")
def achievements(user: dict = Depends(get_current_user)):
    """成就列表（含解锁状态）。访问时自动检查一次新成就。"""
    check_achievements(user["id"])
    conn = get_conn()
    rows = conn.execute(
        "SELECT d.*, CASE WHEN u.id IS NULL THEN 0 ELSE 1 END AS unlocked, "
        "u.create_time AS unlock_time "
        "FROM achievement_defs d LEFT JOIN user_achievements u "
        "ON u.achievement_code=d.code AND u.user_id=? ORDER BY d.condition_value",
        (user["id"],),
    ).fetchall()
    conn.close()
    return {"ok": True, "list": [dict(r) for r in rows]}


# ---------- 学习报告 ----------

@router.get("/report/overview")
def report_overview(user: dict = Depends(get_current_user)):
    conn = get_conn()
    uid = user["id"]
    def one(sql, args=()):
        r = conn.execute(sql, args).fetchone()
        return dict(r) if r else {}
    stats = {
        "study_days": one("SELECT COUNT(*) AS c FROM checkins WHERE user_id=?", (uid,)).get("c", 0),
        "total_minutes": one("SELECT COALESCE(SUM(minutes),0) AS c FROM checkins WHERE user_id=?", (uid,)).get("c", 0),
        "chat_count": one("SELECT COUNT(*) AS c FROM speech_messages WHERE role='user' AND conversation_id IN (SELECT id FROM speech_conversations WHERE user_id=?)", (uid,)).get("c", 0),
        "essay_count": one("SELECT COUNT(*) AS c FROM essays WHERE user_id=?", (uid,)).get("c", 0),
        "avg_score": one("SELECT ROUND(AVG(score),1) AS c FROM essays WHERE user_id=?", (uid,)).get("c") or 0,
        "vocab_count": one("SELECT COUNT(*) AS c FROM vocab_cards WHERE user_id=?", (uid,)).get("c", 0),
        "mastered_count": one("SELECT COUNT(*) AS c FROM vocab_cards WHERE user_id=? AND mastery>=4", (uid,)).get("c", 0),
        "wrong_count": one("SELECT COUNT(*) AS c FROM wrong_questions WHERE user_id=?", (uid,)).get("c", 0),
        "practice_count": one("SELECT COUNT(*) AS c FROM practice_records WHERE user_id=?", (uid,)).get("c", 0),
        "achievement_count": one("SELECT COUNT(*) AS c FROM user_achievements WHERE user_id=?", (uid,)).get("c", 0),
    }
    wrong_types = conn.execute(
        "SELECT question_type AS name, COUNT(*) AS value FROM wrong_questions "
        "WHERE user_id=? GROUP BY question_type", (uid,)
    ).fetchall()
    conn.close()
    stats["wrong_by_type"] = [dict(r) for r in wrong_types]
    return {"ok": True, "stats": stats}


@router.get("/report/daily")
def report_daily(days: int = 7, user: dict = Depends(get_current_user)):
    """最近 N 天每日学习统计（折线图数据源）。"""
    days = max(2, min(days, 30))
    conn = get_conn()
    rows = conn.execute(
        "SELECT stat_date AS date, words, sentences, conversations, essays, practices, minutes "
        "FROM daily_stats WHERE user_id=? AND stat_date>=date('now','localtime',?) "
        "ORDER BY stat_date",
        (user["id"], f"-{days-1} days"),
    ).fetchall()
    conn.close()
    # 补齐缺失日期，保证图表连续
    data_map = {r["date"]: dict(r) for r in rows}
    result = []
    for i in range(days - 1, -1, -1):
        d = (datetime.date.today() - datetime.timedelta(days=i)).isoformat()
        if d in data_map:
            result.append(data_map[d])
        else:
            result.append({"date": d, "words": 0, "sentences": 0,
                           "conversations": 0, "essays": 0, "practices": 0, "minutes": 0})
    return {"ok": True, "days": result}
