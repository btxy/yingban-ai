"""端到端测试：背单词功能 + 词库查询（开发验证脚本）。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fastapi.testclient import TestClient
from app.main import app
from app.database import init_db

init_db()
c = TestClient(app)

login = c.post("/api/user/login", json={"username": "student", "password": "123456"}).json()
h = {"Authorization": "Bearer " + login["token"]}
print("login:", login.get("ok"))

# 1. 词库分级
lv = c.get("/api/learn/levels").json()
print("levels:", [(x["name"], x["count"]) for x in lv["levels"]], "total:", lv["total"])
assert lv["total"] > 1500, "词库总量不足"

# 2. 词库查询（用户截图里查不到的词）
for q in ["proficiency", "reply", "internet"]:
    r = c.get(f"/api/vision/wordbank?keyword={q}").json()
    hit = any(w["word"] == q for w in r["words"])
    print(f"wordbank[{q}]:", hit, "->", r["words"][0]["meaning"] if r["words"] else "NONE")
    assert hit, f"{q} 未收录"

# 3. 取学习卡片
batch = c.post("/api/learn/batch", headers=h, json={"level": "intermediate", "size": 8}).json()
print("batch cards:", len(batch["cards"]), "pool:", batch["pool_size"])
assert len(batch["cards"]) == 8
card = batch["cards"][0]
print("sample card:", card["word"], card["meaning"])

# 4. 标记认识/不认识
m1 = c.post("/api/learn/mark", headers=h, json={"word": card["word"], "familiar": False}).json()
print("mark unknown:", m1)
m2 = c.post("/api/learn/mark", headers=h, json={"word": card["word"], "familiar": True}).json()
print("mark familiar:", m2)

# 5. 只取待巩固词
unf = c.post("/api/learn/batch", headers=h, json={"level": "intermediate", "size": 5, "only_unfamiliar": True}).json()
print("unfamiliar batch:", len(unf["cards"]))

# 6. 一键收藏到生词本
add = c.post("/api/learn/add-to-vocab", headers=h, json={"word": "proficiency"}).json()
print("add-to-vocab:", add)

# 7. 统计
st = c.get("/api/learn/stats", headers=h).json()
print("stats:", st)

# 8. 识图提取也用大词库
ex = c.post("/api/vision/extract", headers=h, json={"text": "Internet protocol header and proficiency matter."}).json()
print("extract:", [(w["word"], w["in_bank"]) for w in ex["words"][:5]])
assert all(w["in_bank"] for w in ex["words"][:5]), "识图提取未命中词库"

print("LEARN_TEST_DONE")
