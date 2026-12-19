"""公共依赖：当前用户解析。"""
from fastapi import Header, HTTPException
from app.security import user_by_token


def get_current_user(authorization: str = Header(default="")) -> dict:
    token = authorization
    if token.startswith("Bearer "):
        token = token[7:]
    user = user_by_token(token)
    if not user:
        raise HTTPException(status_code=401, detail="未登录或登录已过期，请重新登录")
    return dict(user)
