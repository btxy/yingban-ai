"""后端冒烟测试：验证导入、建库、核心接口。"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app
from app.database import init_db, get_conn, DB_PATH

init_db()
print("IMPORT_OK")
print("DB_PATH:", DB_PATH)
print("ROUTES:", len(app.routes))

conn = get_conn()
for table in ["users", "vocab_cards", "checkins", "achievement_defs",
              "game_scores", "review_plan", "daily_stats"]:
    cnt = conn.execute(f"SELECT COUNT(*) AS c FROM {table}").fetchone()["c"]
    print(f"  {table}: {cnt}")
conn.close()

from fastapi.testclient import TestClient
client = TestClient(app)

r = client.get("/api/health")
print("health:", r.status_code, r.json())

r = client.post("/api/user/login", json={"username": "student", "password": "123456"})
print("login:", r.status_code, r.json().get("ok"))
token = r.json().get("token", "")
headers = {"Authorization": "Bearer " + token}

for path in [
    "/api/speech/scenes",
    "/api/vision/wordbank",
    "/api/game/types",
    "/api/game/question?game_type=choice",
    "/api/gamify/achievements",
    "/api/gamify/checkin/status",
    "/api/gamify/report/overview",
    "/api/gamify/report/daily?days=7",
    "/api/vision/vocab/list",
    "/api/game/review/due",
    "/api/game/review/stats",
    "/api/game/leaderboard",
]:
    r = client.get(path, headers=headers)
    print(f"GET {path}: {r.status_code} -> {str(r.json())[:100]}")

r = client.post("/api/vision/extract", headers=headers, json={
    "text": "Reading is beneficial and important. We should protect the environment. "
            "This book is beautiful. Travel broadens the mind.",
})
print("extract:", r.status_code, str(r.json())[:300])

r = client.post("/api/gamify/checkin", headers=headers, json={"minutes": 10, "activities": "单词训练"})
print("checkin:", r.status_code, str(r.json())[:200])

print("SMOKE_TEST_DONE")
