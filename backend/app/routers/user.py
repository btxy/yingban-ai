"""用户模块：注册、登录、登出、个人信息。"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from app.database import get_conn, log_action
from app.security import hash_password, verify_password, create_token, logout
from app.deps import get_current_user

router = APIRouter(prefix="/api/user", tags=["用户"])


class RegisterReq(BaseModel):
    username: str = Field(min_length=2, max_length=30)
    password: str = Field(min_length=6, max_length=50)
    real_name: str = ""
    grade: str = ""
    english_level: str = "四级"


class LoginReq(BaseModel):
    username: str
    password: str


class ProfileReq(BaseModel):
    real_name: str = ""
    grade: str = ""
    english_level: str = ""


@router.post("/register")
def register(req: RegisterReq):
    conn = get_conn()
    exist = conn.execute("SELECT id FROM users WHERE username=?", (req.username,)).fetchone()
    if exist:
        conn.close()
        raise HTTPException(status_code=400, detail="用户名已存在")
    conn.execute(
        "INSERT INTO users (username, password, role, real_name, grade, english_level) VALUES (?,?,?,?,?,?)",
        (req.username, hash_password(req.password), "student", req.real_name, req.grade, req.english_level),
    )
    conn.commit()
    conn.close()
    return {"ok": True, "message": "注册成功，请登录"}


@router.post("/login")
def login(req: LoginReq):
    conn = get_conn()
    row = conn.execute("SELECT * FROM users WHERE username=?", (req.username,)).fetchone()
    conn.close()
    if not row or not verify_password(req.password, row["password"]):
        raise HTTPException(status_code=400, detail="账号或密码错误")
    user = dict(row)
    token = create_token(user["id"])
    log_action(user["id"], "登录", f"用户 {user['username']} 登录系统")
    return {
        "ok": True,
        "token": token,
        "user": {
            "id": user["id"],
            "username": user["username"],
            "role": user["role"],
            "real_name": user["real_name"],
            "grade": user["grade"],
            "english_level": user["english_level"],
        },
    }


@router.post("/logout")
def do_logout(user: dict = Depends(get_current_user)):
    log_action(user["id"], "登出", f"用户 {user['username']} 退出系统")
    return {"ok": True}


@router.get("/me")
def me(user: dict = Depends(get_current_user)):
    return {"ok": True, "user": user}


@router.post("/profile")
def update_profile(req: ProfileReq, user: dict = Depends(get_current_user)):
    conn = get_conn()
    conn.execute(
        "UPDATE users SET real_name=?, grade=?, english_level=? WHERE id=?",
        (req.real_name, req.grade, req.english_level, user["id"]),
    )
    conn.commit()
    conn.close()
    log_action(user["id"], "更新资料", f"用户 {user['username']} 更新个人信息")
    return {"ok": True, "message": "资料已更新"}
