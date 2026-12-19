"""系统模块：教师工作台（班级学情画像 / 错题归因 / 学情预警）与管理控制台（数据总览 / 内容审计 / 系统健康 / 用户与日志）。"""
from datetime import date, timedelta
import os
import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from app.database import get_conn, log_action, DB_PATH
from app.deps import get_current_user
from app.security import hash_password

router = APIRouter(prefix="/api/system", tags=["教师工作台与管理控制台"])


def _check_role(user: dict, role: str):
    if user["role"] != role:
        raise HTTPException(status_code=403, detail="权限不足：需要" + role + "角色")


def _rows(conn, sql, params=()):
    return [dict(r) for r in conn.execute(sql, params).fetchall()]


def _last7_days():
    """返回最近 7 天日期（含今天），升序。"""
    today = date.today()
    return [(today - timedelta(days=i)).isoformat() for i in range(6, -1, -1)]


# ============================================================
#                    教师工作台
# ============================================================

@router.get("/teacher/stats")
def teacher_stats(user: dict = Depends(get_current_user)):
    """兼容旧接口：班级学情统计汇总。"""
    _check_role(user, "teacher")
    conn = get_conn()
    students = conn.execute(
        "SELECT id, username, real_name, grade, english_level FROM users WHERE role='student' ORDER BY id"
    ).fetchall()
    result = []
    for s in students:
        sid = s["id"]
        conv = conn.execute("SELECT COUNT(*) AS c FROM speech_conversations WHERE user_id=?", (sid,)).fetchone()["c"]
        msgs = conn.execute(
            "SELECT COUNT(*) AS c FROM speech_messages WHERE conversation_id IN (SELECT id FROM speech_conversations WHERE user_id=?)", (sid,)
        ).fetchone()["c"]
        essays = conn.execute("SELECT COUNT(*) AS c, AVG(score) AS avg FROM essays WHERE user_id=?", (sid,)).fetchone()
        wrongs = conn.execute("SELECT COUNT(*) AS c FROM wrong_questions WHERE user_id=?", (sid,)).fetchone()["c"]
        practices = conn.execute("SELECT COUNT(*) AS c FROM practice_records WHERE user_id=?", (sid,)).fetchone()["c"]
        result.append({
            "student": dict(s), "conversations": conv, "messages": msgs,
            "essays": essays["c"] if essays else 0,
            "avg_score": round(essays["avg"], 1) if essays and essays["avg"] else 0,
            "wrongs": wrongs, "practices": practices,
        })
    conn.close()
    return {"ok": True, "students": result}


@router.get("/teacher/overview")
def teacher_overview(user: dict = Depends(get_current_user)):
    """教师工作台首页：班级整体指标 + 近 7 天活跃趋势 + 薄弱题型 + 活跃之星。"""
    _check_role(user, "teacher")
    conn = get_conn()
    n_students = conn.execute("SELECT COUNT(*) c FROM users WHERE role='student'").fetchone()["c"]

    def scalar(sql, params=()):
        r = conn.execute(sql, params).fetchone()
        return r[0] if r and r[0] is not None else 0

    summary = {
        "students": n_students,
        "essays": scalar("SELECT COUNT(*) FROM essays"),
        "avg_score": round(scalar("SELECT AVG(score) FROM essays"), 1),
        "conversations": scalar("SELECT COUNT(*) FROM speech_conversations"),
        "speech_messages": scalar("SELECT COUNT(*) FROM speech_messages"),
        "wrongs": scalar("SELECT COUNT(*) FROM wrong_questions"),
        "practices": scalar("SELECT COUNT(*) FROM practice_records"),
        "vocab": scalar("SELECT COUNT(*) FROM vocab_cards"),
        "checkin_days": scalar("SELECT COUNT(*) FROM checkins"),
        "study_minutes": scalar("SELECT SUM(minutes) FROM daily_stats"),
    }

    # 近 7 天活跃趋势
    trend = []
    for d in _last7_days():
        r = conn.execute(
            "SELECT COALESCE(SUM(words),0) w, COALESCE(SUM(essays),0) e, "
            "COALESCE(SUM(practices),0) p, COALESCE(SUM(conversations),0) c, COALESCE(SUM(minutes),0) m "
            "FROM daily_stats WHERE stat_date=?", (d,)
        ).fetchone()
        trend.append({"date": d[5:], "words": r["w"], "essays": r["e"],
                      "practices": r["p"], "conversations": r["c"], "minutes": r["m"]})

    # 薄弱题型分布（错题按题型聚合）
    wrong_by_type = _rows(conn,
        "SELECT question_type AS name, COUNT(*) AS value FROM wrong_questions "
        "GROUP BY question_type ORDER BY value DESC")
    # 错题来源分布
    wrong_by_source = _rows(conn,
        "SELECT COALESCE(NULLIF(source_type,''),'其他') AS name, COUNT(*) AS value FROM wrong_questions "
        "GROUP BY COALESCE(NULLIF(source_type,''),'其他') ORDER BY value DESC")
    # 活跃之星（按学习时长）
    stars = _rows(conn,
        "SELECT u.id, u.real_name, u.username, u.avatar, "
        "COALESCE(SUM(d.minutes),0) AS minutes, COUNT(d.id) AS active_days "
        "FROM users u LEFT JOIN daily_stats d ON d.user_id=u.id "
        "WHERE u.role='student' GROUP BY u.id ORDER BY minutes DESC, active_days DESC LIMIT 5")
    conn.close()
    return {"ok": True, "summary": summary, "trend": trend,
            "wrong_by_type": wrong_by_type, "wrong_by_source": wrong_by_source, "stars": stars}


@router.get("/teacher/students")
def teacher_students(user: dict = Depends(get_current_user)):
    """学生画像列表：每生带学习画像、薄弱点与预警等级。"""
    _check_role(user, "teacher")
    conn = get_conn()
    students = conn.execute(
        "SELECT id, username, real_name, grade, english_level, avatar FROM users WHERE role='student' ORDER BY id"
    ).fetchall()
    days = _last7_days()
    ph = ",".join("?" for _ in days)
    result = []
    for s in students:
        sid = s["id"]
        essays = conn.execute("SELECT COUNT(*) c, COALESCE(AVG(score),0) avg FROM essays WHERE user_id=?", (sid,)).fetchone()
        conv = conn.execute("SELECT COUNT(*) c FROM speech_conversations WHERE user_id=?", (sid,)).fetchone()["c"]
        wrongs = conn.execute("SELECT COUNT(*) c FROM wrong_questions WHERE user_id=?", (sid,)).fetchone()["c"]
        practices = conn.execute("SELECT COUNT(*) c FROM practice_records WHERE user_id=?", (sid,)).fetchone()["c"]
        vocab = conn.execute("SELECT COUNT(*) c FROM vocab_cards WHERE user_id=?", (sid,)).fetchone()["c"]
        recent = conn.execute(
            f"SELECT COALESCE(SUM(minutes),0) m, COUNT(DISTINCT stat_date) d, COALESCE(SUM(words),0) w "
            f"FROM daily_stats WHERE user_id=? AND stat_date IN ({ph})", (sid, *days)
        ).fetchone()
        # 该生最薄弱题型
        weak = conn.execute(
            "SELECT question_type name, COUNT(*) c FROM wrong_questions WHERE user_id=? "
            "GROUP BY question_type ORDER BY c DESC LIMIT 1", (sid,)
        ).fetchone()
        # 综合活跃分（0-100）：学习时长 + 活跃天数 + 作文 + 口语 + 词库
        activity = min(100, round(recent["m"] / 3 + recent["d"] * 5 + essays["c"] * 3 + conv * 2 + min(vocab, 20)))
        if activity >= 60 and essays["avg"] >= 75:
            level = "good"      # 绿灯：表现良好
        elif activity >= 25 or essays["avg"] >= 60:
            level = "warning"   # 黄灯：需要关注
        else:
            level = "danger"    # 红灯：学习预警
        result.append({
            "student": dict(s), "essays": essays["c"], "avg_score": round(essays["avg"], 1),
            "conversations": conv, "wrongs": wrongs, "practices": practices, "vocab": vocab,
            "recent_minutes": recent["m"], "recent_days": recent["d"], "recent_words": recent["w"],
            "weak_type": weak["name"] if weak else "", "activity": activity, "level": level,
        })
    conn.close()
    # 活跃分降序，便于默认看到优秀生与需关注学生
    result.sort(key=lambda x: -x["activity"])
    return {"ok": True, "students": result}


@router.get("/teacher/student/{student_id}")
def teacher_student_detail(student_id: int, user: dict = Depends(get_current_user)):
    """单个学生完整画像：错题（题目/我的答案/正确答案/解析）、作文（分数/AI点评/范文）、口语全文、生词本、游戏、打卡、背词进度。"""
    _check_role(user, "teacher")
    conn = get_conn()
    s = conn.execute("SELECT id, username, real_name, grade, english_level, avatar, create_time FROM users WHERE id=? AND role='student'", (student_id,)).fetchone()
    if not s:
        conn.close()
        raise HTTPException(status_code=404, detail="学生不存在")

    # 错题详情（核心：让教师看到学生到底哪里错）
    wrongs = _rows(conn,
        "SELECT id, question_type, source_type, question, my_answer, correct_answer, analysis, create_time "
        "FROM wrong_questions WHERE user_id=? ORDER BY id DESC LIMIT 100", (student_id,))
    # 作文（含 AI 点评与范文）
    essays = _rows(conn,
        "SELECT id, essay_type, score, content, ai_comment, ai_result, create_time "
        "FROM essays WHERE user_id=? ORDER BY id DESC LIMIT 100", (student_id,))
    # 口语会话 + 每会话最近 6 条消息
    convs = _rows(conn,
        "SELECT id, scene, title, status, create_time FROM speech_conversations WHERE user_id=? ORDER BY id DESC LIMIT 30", (student_id,))
    for c in convs:
        c["messages"] = _rows(conn,
            "SELECT role, content, feedback, create_time FROM speech_messages WHERE conversation_id=? ORDER BY id DESC LIMIT 6", (c["id"],))
    # 生词本
    vocab = _rows(conn,
        "SELECT word, meaning, example, phonetic, source, mastery, review_count, next_review, create_time "
        "FROM vocab_cards WHERE user_id=? ORDER BY mastery ASC, id DESC LIMIT 100", (student_id,))
    # 游戏成绩
    games = _rows(conn,
        "SELECT game_type, score, detail, create_time FROM game_scores WHERE user_id=? ORDER BY score DESC LIMIT 20", (student_id,))
    # 打卡
    checkins = _rows(conn,
        "SELECT checkin_date, minutes, activities FROM checkins WHERE user_id=? ORDER BY checkin_date DESC LIMIT 30", (student_id,))
    # 背词进度中"不认识"的词（重点巩固）
    learn_weak = _rows(conn,
        "SELECT word, review_count, last_review FROM learn_progress WHERE user_id=? AND familiar=0 ORDER BY review_count DESC LIMIT 50", (student_id,))
    # 近 7 天趋势
    days = _last7_days()
    ph = ",".join("?" for _ in days)
    trend = _rows(conn,
        f"SELECT stat_date, words, sentences, conversations, essays, practices, minutes "
        f"FROM daily_stats WHERE user_id=? AND stat_date IN ({ph}) ORDER BY stat_date", (student_id, *days))

    overview = {
        "wrongs": len(wrongs), "essays": len(essays), "conversations": len(convs),
        "vocab": len(vocab), "checkins": len(checkins),
        "avg_score": round(sum(e["score"] for e in essays) / len(essays), 1) if essays else 0,
        "weak_words": len(learn_weak),
    }
    conn.close()
    return {"ok": True, "student": dict(s), "overview": overview, "wrongs": wrongs,
            "essays": essays, "conversations": convs, "vocab": vocab, "games": games,
            "checkins": checkins, "learn_weak": learn_weak, "trend": trend}


@router.get("/teacher/wrong-analysis")
def teacher_wrong_analysis(user: dict = Depends(get_current_user)):
    """全班错题归因：题型/来源分布、高频错题 TOP、按学生错题排名。"""
    _check_role(user, "teacher")
    conn = get_conn()
    by_type = _rows(conn,
        "SELECT question_type name, COUNT(*) value, "
        "ROUND(AVG(LENGTH(correct_answer)),0) avg_fix_len "
        "FROM wrong_questions GROUP BY question_type ORDER BY value DESC")
    by_source = _rows(conn,
        "SELECT COALESCE(NULLIF(source_type,''),'其他') name, COUNT(*) value FROM wrong_questions "
        "GROUP BY COALESCE(NULLIF(source_type,''),'其他') ORDER BY value DESC")
    # 高频错题：相同题目聚合，并列出涉及学生
    hot = _rows(conn,
        "SELECT question, question_type, correct_answer, analysis, COUNT(*) cnt "
        "FROM wrong_questions GROUP BY question ORDER BY cnt DESC LIMIT 15")
    for h in hot:
        h["students"] = [r["real_name"] or r["username"] for r in conn.execute(
            "SELECT u.real_name, u.username FROM wrong_questions w JOIN users u ON u.id=w.user_id "
            "WHERE w.question=? GROUP BY u.id", (h["question"],)).fetchall()]
    # 学生错题排名
    by_student = _rows(conn,
        "SELECT u.id, u.real_name, u.username, COUNT(w.id) cnt FROM users u "
        "LEFT JOIN wrong_questions w ON w.user_id=u.id WHERE u.role='student' "
        "GROUP BY u.id ORDER BY cnt DESC LIMIT 20")
    # 反复出错（同一学生同一题出现多次）
    repeated = _rows(conn,
        "SELECT u.real_name, u.username, w.question, COUNT(*) cnt FROM wrong_questions w "
        "JOIN users u ON u.id=w.user_id GROUP BY w.user_id, w.question HAVING cnt>1 "
        "ORDER BY cnt DESC LIMIT 15")
    conn.close()
    return {"ok": True, "by_type": by_type, "by_source": by_source, "hot": hot,
            "by_student": by_student, "repeated": repeated}


@router.get("/teacher/alerts")
def teacher_alerts(user: dict = Depends(get_current_user)):
    """学情预警：按活跃度、作文分、错题量给学生打红黄绿灯并给出具体建议。"""
    _check_role(user, "teacher")
    conn = get_conn()
    students = conn.execute("SELECT id, username, real_name, grade FROM users WHERE role='student' ORDER BY id").fetchall()
    days = _last7_days()
    ph = ",".join("?" for _ in days)
    alerts = []
    for s in students:
        sid = s["id"]
        recent = conn.execute(
            f"SELECT COALESCE(SUM(minutes),0) m, COUNT(DISTINCT stat_date) d FROM daily_stats "
            f"WHERE user_id=? AND stat_date IN ({ph})", (sid, *days)).fetchone()
        essay = conn.execute("SELECT COUNT(*) c, COALESCE(AVG(score),0) avg FROM essays WHERE user_id=?", (sid,)).fetchone()
        wrongs = conn.execute("SELECT COUNT(*) c FROM wrong_questions WHERE user_id=?", (sid,)).fetchone()["c"]
        reasons = []
        if recent["d"] == 0:
            reasons.append("近 7 天无学习记录")
        elif recent["d"] <= 2:
            reasons.append(f"近 7 天仅学习 {recent['d']} 天")
        if essay["c"] == 0:
            reasons.append("尚未提交作文")
        elif essay["avg"] < 60:
            reasons.append(f"作文均分偏低（{round(essay['avg'], 1)}）")
        if wrongs >= 5:
            reasons.append(f"错题累积 {wrongs} 道，需及时巩固")
        if not reasons:
            continue
        level = "danger" if (recent["d"] == 0 or (essay["c"] and essay["avg"] < 60)) else "warning"
        suggestion = ("建议：一对一沟通学习困难，制定每日 15 分钟补课计划"
                      if level == "danger" else "建议：推送针对性练习，鼓励补齐错题与口语训练")
        alerts.append({"student": dict(s), "level": level, "reasons": reasons,
                       "suggestion": suggestion, "recent_days": recent["d"],
                       "avg_score": round(essay["avg"], 1), "wrongs": wrongs})
    conn.close()
    alerts.sort(key=lambda x: (x["level"] != "danger", -x["wrongs"]))
    return {"ok": True, "alerts": alerts,
            "danger_count": sum(1 for a in alerts if a["level"] == "danger"),
            "warning_count": sum(1 for a in alerts if a["level"] == "warning")}


@router.get("/teacher/essays")
def teacher_essays(user: dict = Depends(get_current_user)):
    """作文审阅列表：带学生姓名、分数、AI 点评、范文。"""
    _check_role(user, "teacher")
    conn = get_conn()
    rows = conn.execute(
        "SELECT e.*, u.username, u.real_name, u.grade FROM essays e JOIN users u ON u.id=e.user_id "
        "ORDER BY e.id DESC LIMIT 200").fetchall()
    conn.close()
    return {"ok": True, "essays": [dict(r) for r in rows]}


@router.get("/teacher/wrongs")
def teacher_wrongs(user: dict = Depends(get_current_user)):
    _check_role(user, "teacher")
    conn = get_conn()
    rows = conn.execute(
        "SELECT w.*, u.username, u.real_name FROM wrong_questions w JOIN users u ON u.id=w.user_id ORDER BY w.id DESC LIMIT 200"
    ).fetchall()
    conn.close()
    return {"ok": True, "questions": [dict(r) for r in rows]}


# ============================================================
#                    管理控制台
# ============================================================

@router.get("/admin/overview")
def admin_overview(user: dict = Depends(get_current_user)):
    """系统数据总览：核心指标、近 7 日趋势、角色分布、今日新增、模块数据量。"""
    _check_role(user, "admin")
    conn = get_conn()

    def scalar(sql, params=()):
        r = conn.execute(sql, params).fetchone()
        return r[0] if r and r[0] is not None else 0

    today_s = date.today().isoformat()
    tables = ["users", "speech_conversations", "speech_messages", "essays", "practice_records",
              "wrong_questions", "vocab_cards", "checkins", "game_scores", "review_plan",
              "learn_progress", "daily_stats", "system_logs"]
    table_counts = {t: scalar(f"SELECT COUNT(*) FROM {t}") for t in tables}
    role_dist = _rows(conn, "SELECT role name, COUNT(*) value FROM users GROUP BY role ORDER BY value DESC")
    user_trend = []
    for d in _last7_days():
        c = conn.execute("SELECT COUNT(*) c FROM users WHERE date(create_time)=?", (d,)).fetchone()["c"]
        a = conn.execute("SELECT COUNT(*) c FROM system_logs WHERE date(create_time)=?", (d,)).fetchone()["c"]
        user_trend.append({"date": d[5:], "new_users": c, "actions": a})

    summary = {
        "users": scalar("SELECT COUNT(*) FROM users"),
        "new_today": scalar("SELECT COUNT(*) FROM users WHERE date(create_time)=?", (today_s,)),
        "logs_today": scalar("SELECT COUNT(*) FROM system_logs WHERE date(create_time)=?", (today_s,)),
        "total_actions": scalar("SELECT COUNT(*) FROM system_logs"),
        "total_content": sum(table_counts.values()),
    }
    conn.close()
    return {"ok": True, "summary": summary, "table_counts": table_counts,
            "role_dist": role_dist, "trend": user_trend}


@router.get("/admin/content-audit")
def admin_content_audit(user: dict = Depends(get_current_user)):
    """内容审计：各模块数据量、最活跃用户、内容质量指标。"""
    _check_role(user, "admin")
    conn = get_conn()
    active_users = _rows(conn,
        "SELECT u.id, u.real_name, u.username, u.role, u.avatar, "
        "COALESCE(SUM(d.minutes),0) minutes, COUNT(DISTINCT d.stat_date) active_days, "
        "COALESCE(SUM(d.words),0) words "
        "FROM users u LEFT JOIN daily_stats d ON d.user_id=u.id GROUP BY u.id "
        "ORDER BY minutes DESC, active_days DESC LIMIT 10")
    content_volume = {
        "essays": conn.execute("SELECT COUNT(*) c FROM essays").fetchone()["c"],
        "speech": conn.execute("SELECT COUNT(*) c FROM speech_messages WHERE role='user'").fetchone()["c"],
        "wrongs": conn.execute("SELECT COUNT(*) c FROM wrong_questions").fetchone()["c"],
        "vocab": conn.execute("SELECT COUNT(*) c FROM vocab_cards").fetchone()["c"],
        "checkins": conn.execute("SELECT COUNT(*) c FROM checkins").fetchone()["c"],
        "games": conn.execute("SELECT COUNT(*) c FROM game_scores").fetchone()["c"],
    }
    quality = {
        "essay_avg": round(conn.execute("SELECT COALESCE(AVG(score),0) a FROM essays").fetchone()["a"], 1),
        "essay_max": conn.execute("SELECT COALESCE(MAX(score),0) a FROM essays").fetchone()["a"],
        "wrong_types": conn.execute("SELECT COUNT(DISTINCT question_type) c FROM wrong_questions").fetchone()["c"],
        "mastered_words": conn.execute("SELECT COUNT(*) c FROM vocab_cards WHERE mastery>=4").fetchone()["c"],
        "achievements": conn.execute("SELECT COUNT(*) c FROM user_achievements").fetchone()["c"],
    }
    # 行为类型统计
    action_dist = _rows(conn,
        "SELECT action name, COUNT(*) value FROM system_logs GROUP BY action ORDER BY value DESC LIMIT 12")
    conn.close()
    return {"ok": True, "active_users": active_users, "content_volume": content_volume,
            "quality": quality, "action_dist": action_dist}


@router.get("/admin/health")
def admin_health(user: dict = Depends(get_current_user)):
    """系统健康：数据库完整性、各表记录数、存储空间、运行环境。"""
    _check_role(user, "admin")
    import sys
    conn = get_conn()
    integrity = conn.execute("PRAGMA integrity_check").fetchone()[0]
    tables = ["users", "tokens", "speech_conversations", "speech_messages", "essays", "practice_records",
              "wrong_questions", "system_logs", "vocab_cards", "checkins", "achievement_defs",
              "user_achievements", "game_scores", "review_plan", "learn_progress", "daily_stats"]
    table_counts = {}
    for t in tables:
        try:
            table_counts[t] = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        except Exception:
            table_counts[t] = -1
    conn.close()
    from app.database import db_compat
    try:
        db_size_kb = 0 if db_compat.IS_POSTGRES else round(os.path.getsize(DB_PATH) / 1024, 1)
    except OSError:
        db_size_kb = 0
    db_label = "Neon PostgreSQL" if db_compat.IS_POSTGRES else os.path.basename(DB_PATH)
    return {"ok": True, "integrity": integrity, "db_size_kb": db_size_kb,
            "db_path": db_label, "python": sys.version.split()[0],
            "table_counts": table_counts, "status": "healthy" if integrity == "ok" else "warning"}


@router.get("/admin/users")
def admin_users(user: dict = Depends(get_current_user)):
    _check_role(user, "admin")
    conn = get_conn()
    rows = conn.execute("SELECT * FROM users ORDER BY id").fetchall()
    conn.close()
    return {"ok": True, "users": [dict(r) for r in rows]}


class UserCreateReq(BaseModel):
    username: str = Field(min_length=2, max_length=30)
    password: str = Field(min_length=6, max_length=50)
    role: str = "student"
    real_name: str = ""
    grade: str = ""
    english_level: str = ""


@router.post("/admin/users")
def create_user(req: UserCreateReq, user: dict = Depends(get_current_user)):
    _check_role(user, "admin")
    if req.role not in ("student", "teacher", "admin"):
        raise HTTPException(status_code=400, detail="角色不合法")
    conn = get_conn()
    exist = conn.execute("SELECT id FROM users WHERE username=?", (req.username,)).fetchone()
    if exist:
        conn.close()
        raise HTTPException(status_code=400, detail="用户名已存在")
    conn.execute(
        "INSERT INTO users (username, password, role, real_name, grade, english_level) VALUES (?,?,?,?,?,?)",
        (req.username, hash_password(req.password), req.role, req.real_name, req.grade, req.english_level),
    )
    conn.commit()
    conn.close()
    log_action(user["id"], "管理员新增用户", f"新增 {req.role}：{req.username}")
    return {"ok": True, "message": "用户已创建"}


@router.delete("/admin/users/{target_id}")
def delete_user(target_id: int, user: dict = Depends(get_current_user)):
    _check_role(user, "admin")
    if target_id == user["id"]:
        raise HTTPException(status_code=400, detail="不能删除当前登录账号")
    conn = get_conn()
    cur = conn.execute("DELETE FROM users WHERE id=?", (target_id,))
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="用户不存在")
    log_action(user["id"], "管理员删除用户", f"删除用户ID：{target_id}")
    return {"ok": True, "message": "用户已删除"}


class UserResetReq(BaseModel):
    password: str = Field(min_length=6, max_length=50)


@router.post("/admin/users/{target_id}/reset")
def reset_password(target_id: int, req: UserResetReq, user: dict = Depends(get_current_user)):
    _check_role(user, "admin")
    conn = get_conn()
    cur = conn.execute("UPDATE users SET password=? WHERE id=?", (hash_password(req.password), target_id))
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        raise HTTPException(status_code=404, detail="用户不存在")
    log_action(user["id"], "重置密码", f"重置用户ID：{target_id} 密码")
    return {"ok": True, "message": "密码已重置"}


@router.get("/admin/logs")
def admin_logs(user: dict = Depends(get_current_user)):
    _check_role(user, "admin")
    conn = get_conn()
    rows = conn.execute(
        "SELECT l.*, u.username FROM system_logs l LEFT JOIN users u ON u.id=l.user_id ORDER BY l.id DESC LIMIT 300"
    ).fetchall()
    conn.close()
    return {"ok": True, "logs": [dict(r) for r in rows]}
