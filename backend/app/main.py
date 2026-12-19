"""FastAPI 应用入口：路由注册、静态托管、全局异常处理。

部署说明：
- 同一份服务既为 Capacitor 移动 APP 提供 API，也可在笔记本浏览器中
  直接访问 http://<主机IP>:8000 得到响应式界面，方便答辩演示；
- CORS 全开以适配 APP WebView 的 localhost 源与局域网调试。
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError
import os

from app.database import get_conn, init_db, UPLOAD_DIR
from app.routers import (
    user, speech, essay, practice, wrong_question, system,
    vision, vocab, gamify, learn,
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # backend/
PROJECT_DIR = os.path.dirname(BASE_DIR)                                   # 工程根/
MOBILE_DIR = os.path.join(PROJECT_DIR, "mobile")

app = FastAPI(
    title="智能英语学习陪练 APP 服务端",
    description="软件工程课程设计 · FastAPI 后端 + Capacitor 移动 APP",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def cache_frontend_assets(request: Request, call_next):
    """让 Vercel CDN 缓存公开的首页与静态资源，API 响应保持不缓存。"""
    response = await call_next(request)
    path = request.url.path
    if path == "/" or path.startswith("/static/"):
        response.headers["Cache-Control"] = (
            "public, max-age=300, s-maxage=86400, stale-while-revalidate=86400"
        )
    return response


@app.on_event("startup")
def startup():
    # 云端数据库首次初始化后，后续冷启动只做一次轻量检查，避免重复建表。
    conn = None
    try:
        conn = get_conn()
        try:
            conn.execute("SELECT 1 FROM users LIMIT 1").fetchone()
        except Exception:
            init_db()
    finally:
        if conn is not None:
            conn.close()
    os.makedirs(UPLOAD_DIR, exist_ok=True)


# ---------- 业务路由 ----------
app.include_router(user.router)
app.include_router(speech.router)
app.include_router(essay.router)
app.include_router(practice.router)
app.include_router(wrong_question.router)
app.include_router(system.router)
app.include_router(vision.router)
app.include_router(vocab.router)
app.include_router(gamify.router)
app.include_router(learn.router)


@app.get("/api/health")
def health():
    """健康检查：APP 启动时探测后端是否可达。"""
    return {"ok": True, "service": "english-tutor-api", "version": "2.0.0"}


# ---------- 统一参数校验错误信息 ----------
@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    msgs = []
    for err in exc.errors():
        loc = ".".join(str(x) for x in err.get("loc", []))
        msgs.append(f"{loc}: {err.get('msg', '')}")
    return JSONResponse(status_code=400, content={"detail": "；".join(msgs)[:200]})


# ---------- 静态资源 ----------
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

if os.path.isdir(MOBILE_DIR):
    static_dir = os.path.join(MOBILE_DIR, "static")
    if os.path.isdir(static_dir):
        app.mount("/static", StaticFiles(directory=static_dir), name="static")

    @app.get("/")
    def index():
        return FileResponse(os.path.join(MOBILE_DIR, "index.html"))
else:
    @app.get("/")
    def index():
        return {"message": "移动 APP 前端资源未找到，请检查 mobile 目录",
                "api_docs": "/docs"}
