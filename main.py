from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. 先定义后端的 API 接口
# 注意：因为我们马上要把根目录 "/" 让给前端，所以接口必须加个 /api 前缀
@app.get("/api/data")
def read_api():
    return {"message": "你好！数据已经从 FastAPI 成功传到前端啦！"}

# 2. 把 static 文件夹挂载到根路径 "/"
# html=True 的意思是：如果用户访问 "/"，自动返回 static 里面的 index.html
app.mount("/", StaticFiles(directory="static", html=True), name="static")