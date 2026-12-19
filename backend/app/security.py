"""安全层：密码哈希与登录 Token。"""
import hashlib
import secrets
from app.database import get_conn


def hash_password(raw: str) -> str:
    return hashlib.sha256(raw.encode()).hexdigest()


def verify_password(raw: str, hashed: str) -> bool:
    return hash_password(raw) == hashed


def create_token(user_id: int) -> str:
    token = secrets.token_hex(24)
    conn = get_conn()
    conn.execute("INSERT INTO tokens (token, user_id) VALUES (?,?)", (token, user_id))
    conn.commit()
    conn.close()
    return token


def user_by_token(token: str):
    if not token:
        return None
    conn = get_conn()
    row = conn.execute(
        "SELECT u.* FROM users u JOIN tokens t ON t.user_id = u.id WHERE t.token = ?",
        (token,),
    ).fetchone()
    conn.close()
    return row


def logout(token: str):
    conn = get_conn()
    conn.execute("DELETE FROM tokens WHERE token = ?", (token,))
    conn.commit()
    conn.close()
