"""教师工作台与管理控制台接口端到端测试（不依赖运行中的服务）。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fastapi.testclient import TestClient
from app.main import app

c = TestClient(app)


def login(u, p="123456"):
    r = c.post("/api/user/login", json={"username": u, "password": p})
    assert r.status_code == 200, (u, r.status_code, r.text)
    return {"Authorization": "Bearer " + r.json()["token"]}


def check(name, resp, keys=()):
    assert resp.status_code == 200, (name, resp.status_code, resp.text[:200])
    d = resp.json()
    for k in keys:
        assert k in d, (name, "missing key " + k)
    print("OK", name)
    return d


print("=== TEACHER ===")
t = login("teacher")
check("teacher/overview", c.get("/api/system/teacher/overview", headers=t), ("summary", "trend", "wrong_by_type", "stars"))
st = check("teacher/students", c.get("/api/system/teacher/students", headers=t), ("students",))
if st["students"]:
    sid = st["students"][0]["student"]["id"]
    detail = check("teacher/student/detail", c.get(f"/api/system/teacher/student/{sid}", headers=t),
                   ("student", "wrongs", "essays", "conversations", "vocab", "trend"))
    print("  detail keys:", list(detail.keys()))
    if detail["wrongs"]:
        w = detail["wrongs"][0]
        assert "question" in w and "correct_answer" in w and "analysis" in w
        print("  wrong sample has question/correct_answer/analysis")
check("teacher/wrong-analysis", c.get("/api/system/teacher/wrong-analysis", headers=t), ("by_type", "hot", "by_student"))
check("teacher/alerts", c.get("/api/system/teacher/alerts", headers=t), ("alerts", "danger_count"))
check("teacher/essays", c.get("/api/system/teacher/essays", headers=t), ("essays",))
check("teacher/wrongs", c.get("/api/system/teacher/wrongs", headers=t), ("questions",))
# 权限隔离：教师不能访问管理员接口
r = c.get("/api/system/admin/overview", headers=t)
assert r.status_code == 403, r.status_code
print("OK teacher->admin forbidden (403)")

print("=== ADMIN ===")
a = login("admin")
check("admin/overview", c.get("/api/system/admin/overview", headers=a), ("summary", "table_counts", "role_dist", "trend"))
check("admin/content-audit", c.get("/api/system/admin/content-audit", headers=a), ("active_users", "content_volume", "quality", "action_dist"))
check("admin/health", c.get("/api/system/admin/health", headers=a), ("integrity", "table_counts", "status"))
check("admin/users", c.get("/api/system/admin/users", headers=a), ("users",))
check("admin/logs", c.get("/api/system/admin/logs", headers=a), ("logs",))
r = c.get("/api/system/teacher/overview", headers=a)
assert r.status_code == 403, r.status_code
print("OK admin->teacher forbidden (403)")
print("ADMIN_TEACHER_TEST_DONE")
