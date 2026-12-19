"""端到端业务流程测试（临时脚本）。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app
from fastapi.testclient import TestClient

c = TestClient(app)
login = c.post("/api/user/login", json={"username": "student", "password": "123456"}).json()
h = {"Authorization": "Bearer " + login["token"]}
print("== 登录 OK ==")

# 1. 识图流程
r = c.post("/api/vision/extract", headers=h, json={
    "text": "The beneficial environment is important. Travel and culture make life pleasant."})
words = r.json()["words"]
print("1. 识图提取:", [w["word"] for w in words])
w = words[0]["word"]
r = c.post("/api/vision/vocab/add", headers=h, json={
    "word": w, "meaning": words[0]["meaning"], "source": "image"})
print("2. 加入生词本:", r.json())
cid = r.json()["card_id"]
r = c.post(f"/api/vision/vocab/{cid}/review", headers=h, json={"known": True})
print("3. 复习卡片:", r.json())

# 2. 游戏流程
r = c.get("/api/game/question?game_type=choice", headers=h).json()["question"]
print("4. 游戏题目:", r["prompt"], "答案:", r["answer"])
c.post("/api/game/submit", headers=h, json={"game_type": "choice", "word": r["answer"],
       "answer": r["answer"], "correct": True})
r = c.post("/api/game/round", headers=h, json={"game_type": "choice", "score": 80,
           "total": 10, "correct_count": 8})
print("5. 保存成绩:", r.json())
print("6. 排行榜:", c.get("/api/game/leaderboard", headers=h).json()["list"][:2])

# 3. 口语 + 成就
r = c.post("/api/speech/chat", headers=h, json={"scene": "日常对话", "message": "Hello, how are you?"})
print("7. 口语对话:", r.status_code, str(r.json())[:160])

# 4. 作文
r = c.post("/api/essay/review", headers=h, json={
    "essay_type": "议论文",
    "content": "Learning English is important. However, many students find it difficult. "
               "In my opinion, practice makes perfect. Therefore, we should read and speak every day. "
               "Moreover, beneficial methods can improve our skills significantly. " * 3})
print("8. 作文批改:", r.status_code, "得分", r.json().get("score"))

# 5. 打卡 + 成就
r = c.post("/api/gamify/checkin", headers=h, json={"minutes": 20, "activities": "综合学习"})
print("9. 打卡:", r.json())
r = c.get("/api/gamify/achievements", headers=h).json()
print("10. 成就解锁:", [(a["name"], a["unlocked"]) for a in r["list"]])

# 6. 报告
r = c.get("/api/gamify/report/overview", headers=h).json()
print("11. 学习报告:", r["stats"])
print("FLOW_TEST_DONE")
