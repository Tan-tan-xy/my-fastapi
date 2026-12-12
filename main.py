"""AI Place · 个人主页后端入口

启动：venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
接口文档：http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from api import contact, diaries, health, profile, projects

app = FastAPI(
    title="AI Place API",
    description="个人主页接口：站点信息 / 作品 / 日记 / 留言",
    version="0.1.0",
)

# 开发期前端跑在 5173，直连后端时才需要 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 顺序固定：先注册所有 /api 接口，最后再把 "/" 让给前端静态文件。
# 如果把 mount 写在前面，所有接口都会被静态目录吞掉。
app.include_router(health.router, prefix="/api", tags=["health"])
app.include_router(profile.router, prefix="/api", tags=["profile"])
app.include_router(projects.router, prefix="/api", tags=["projects"])
app.include_router(diaries.router, prefix="/api", tags=["diaries"])
app.include_router(contact.router, prefix="/api", tags=["contact"])

app.mount("/", StaticFiles(directory="static", html=True), name="static")
