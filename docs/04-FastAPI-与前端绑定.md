# 第 4 章 · FastAPI 怎么和前端绑定

> 「绑定」不是一个动作，是两个约定：**谁托管谁**，和**数据长什么样**。
> 这一章把这两件事拆开讲，最后给一个「加新接口」的完整练习。

---

## 4.1 三种前后端组合方式，先选一种

| 方式 | 结构 | 什么时候用 |
|---|---|---|
| **A. 同源托管**（本项目） | FastAPI 把 `static/` 挂在 `/`，接口在 `/api/**` | 个人站、后台、单体应用。一个域名、一个进程、零配置 |
| B. 前后端分域 | 前端在 CDN/另一个域名，后端在 api.xxx.com | 前端要独立发布、要上 CDN、多端共用一套 API |
| C. 反向代理 | Nginx 把 `/` 给前端、`/api` 给后端 | 同上，但想让用户看到同一个域名 |

本项目选 A 的理由：

```text
✓ 不需要配 CORS（同源）
✓ 不需要 Nginx
✓ 一个 uvicorn 进程跑完整站
✓ 部署就是 git pull + 重启
✗ 前端改动必须重新构建（这点被 outDir 直接指向 static 化解了）
```

B 和 C 的复杂度都花在「跨域」和「多一个组件要维护」上，个人主页完全不需要。

---

## 4.2 一次请求的完整链路

```text
浏览器 GET /api/projects?limit=6&offset=0
   │
   ├─ 生产环境：请求打到你的域名 → uvicorn
   └─ 开发环境：请求打到 localhost:5173 → Vite 代理转发 → 127.0.0.1:8000
   │
FastAPI 按注册顺序匹配路由
   │
   ├─ /api/health     → api/health.py
   ├─ /api/profile    → api/profile.py
   ├─ /api/projects   → api/projects.py   ← 命中
   ├─ /api/diaries    → api/diaries.py
   ├─ /api/contact    → api/contact.py
   └─ mount("/")      → static/           ← 都没命中才走这里
   │
projects.py 的函数执行：
   items = 从 content/seed.py 的 PROJECTS 里切一段
   return {"items": ..., "total": ...}
   │
FastAPI 用 response_model=ProjectPage 校验并序列化
   │
JSON 回到浏览器 → res.json() → data.value = ... → Vue 重渲染
```

**关键点**：`mount("/")` 是兜底，永远排在最后。它的存在让「页面」和「接口」共用一个端口，这就是所谓「绑定」。

---

## 4.3 `main.py` 逐段读

```python
# main.py:29-35
app.include_router(health.router,   prefix="/api", tags=["health"])
app.include_router(profile.router,  prefix="/api", tags=["profile"])
app.include_router(projects.router, prefix="/api", tags=["projects"])
app.include_router(diaries.router,  prefix="/api", tags=["diaries"])
app.include_router(contact.router,  prefix="/api", tags=["contact"])

app.mount("/", StaticFiles(directory="static", html=True), name="static")
```

四件事：

1. **`prefix="/api"`**：每个路由文件内部只写 `/projects`，前缀在这里统一加。改前缀只改一处。
2. **`tags=["projects"]`**：只影响 `/docs` 里的分组展示，对功能无影响，但文档好看很多。
3. **`html=True`**：请求 `/` 时自动返回 `static/index.html`。没有它，访问根路径会 404。
4. **顺序**：路由在前、挂载在后。反了就是第 2 章坑 9。

---

## 4.4 路由拆分：一个文件一个资源

[api/projects.py](../api/projects.py) 全文：

```python
from fastapi import APIRouter
from content.seed import PROJECTS
from schemas import ProjectPage

router = APIRouter()

@router.get("/projects", response_model=ProjectPage)
def list_projects(limit: int = 12, offset: int = 0, featured: bool | None = None):
    items = PROJECTS if featured is None else [p for p in PROJECTS if p["featured"] is featured]
    return {"items": items[offset : offset + limit], "total": len(items)}
```

三个设计选择：

- **`APIRouter` 而不是 `@app.get`**：路由文件不 import `app`，就不会和入口文件互相依赖（循环导入）。
- **函数不带括号**：`limit: int = 12` 是 FastAPI 的「查询参数声明」。写在这里，FastAPI 自动做三件事：从 URL 取值、类型转换、在 `/docs` 里生成参数说明。
- **`featured: bool | None = None`**：`None` 表示「不过滤」，`true/false` 表示过滤。这样同一个接口同时服务「全部作品」和「精选作品」。

对比一下前端调用：

```js
apiGet('/api/projects', { limit: 12 })                       // 全部
apiGet('/api/projects', { featured: true, limit: 4 })        // 精选
```

参数名必须一字不差——这就是「约定」。

---

## 4.5 `schemas.py`：这不是文档，是契约

```python
# schemas.py:22
class Project(BaseModel):
    id: int
    title: str
    summary: str
    cover_url: str | None = None
    tags: list[str] = Field(default_factory=list)
    repo_url: str | None = None
    demo_url: str | None = None
    featured: bool = False
```

`response_model=ProjectPage` 带来三件事：

1. **过滤**：`return` 的字典里有额外字段，也不会漏给前端。
2. **校验**：类型对不上会在开发期就报错，而不是等前端拿到 `null` 去崩。
3. **文档**：`/docs` 里的响应示例是自动生成的，前端对着它写代码就够了。

**为什么前端能「照着写」**：因为有这份模型，前端可以先用假数据把页面做成型，字段名、类型、可空性全部确定。真正联调时只需要把模拟数据换成 `fetch`。

> 这条是整套方案最重要的工程习惯：**先冻结形状，再写两边的实现。** 形状变了，是双方一起改；形状没变，谁出问题一目了然。

**`str | None = None` 的含意**：这个字段可能没有。前端就必须处理「没有封面图」的情况——[ProjectCard.vue](../my-frontend/src/components/ProjectCard.vue) 里干脆不用图片，用渐变 + 编号做视觉，于是没有封面也不会难看。这是接口的可空性反过来影响设计的例子。

---

## 4.6 分页：为什么一开始就要有 `limit/offset/total`

```python
return {"items": items[offset : offset + limit], "total": len(items)}
```

```js
// WorksView.vue:13
const { data: page } = useAsync(
  () => apiGet('/api/projects', { limit: PAGE_SIZE, offset: offset.value }),
  { items: [], total: 0 },
)
```

好处：

- 作品从 6 个变成 60 个，前端**一行不用改**，翻页按钮自动出现（`pageCount > 1` 才渲染）。
- `total` 让前端能算出总页数，不用「下一页有数据 = 还有」这种猜法。

**如果一开始不做分页**，等数据多了再加，前端要改列表、改渲染、改翻页组件——一次返工。

---

## 4.7 CORS：什么时候才真的需要

```python
# main.py:19
app.add_middleware(CORSMiddleware, allow_origins=["*"], ...)
```

**本项目其实不需要它**：

| 场景 | 是否同源 | 需要 CORS |
|---|---|---|
| 生产：`https://你的域名/` 请求 `/api` | 同源 | ❌ |
| 开发：`localhost:5173` 经 Vite 代理请求 `/api` | 浏览器视角同源 | ❌ |
| 开发：前端直连 `http://127.0.0.1:8000/api`（不走代理） | 跨域 | ✅ |

留着它只是兜底（比如你临时把 `BASE` 改成绝对地址调试）。等真要加反向代理时，可以删掉。

⚠️ 一个必知的坑：`allow_origins=["*"]` 和 `allow_credentials=True` 在浏览器规范里互斥。以后要用 Cookie，必须把 `*` 换成具体域名。

---

## 4.8 开发代理：让「开发」和「生产」走同一份代码

```js
// vite.config.js:19
proxy: { '/api': { target: 'http://127.0.0.1:8000', changeOrigin: true } }
```

它做的事：浏览器请求 `localhost:5173/api/profile` → Vite 转发到 `127.0.0.1:8000/api/profile` → 把响应原样返回。

于是前端代码里永远只写：

```js
fetch('/api/profile')
```

**生产环境**这一行同样有效，因为那时 `/api/profile` 就是自己域名下的路径。

这就是「一份代码跑两种环境」的关键：**让环境差异消失在构建工具里，而不是散落在业务代码里。**

---

## 4.9 部署：三条命令

```powershell
# 1. 拉代码
git pull

# 2. 装依赖（第一次或 requirements.txt 变了才需要）
D:\my-fastapi\venv\Scripts\python.exe -m pip install -r requirements.txt

# 3. 启动
D:\my-fastapi\venv\Scripts\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000
```

细节：

- **`--reload` 只在开发用**。它会监控文件变化并重启进程，生产环境上是纯负担。
- **`--host 0.0.0.0`**：监听所有网卡。不加的话只能本机访问，外网打不开。
- **服务器不需要 Node**：前端已在 `static/` 里构建好。
- 想让它后台常驻，Windows 用 `nssm` / 计划任务，Linux 用 `systemd` 或 `supervisor`。

---

## 4.10 实战：把 `SKILLS` 从硬编码搬到后端

现在技能条写死在 [HomeView.vue:11](../my-frontend/src/views/HomeView.vue#L11)，改一次要重新构建前端。把它变成接口，只需要四步。

### 第 1 步：加模型（`schemas.py`）

```python
class Skill(BaseModel):
    name: str
    level: int
    note: str = ""


class SkillList(BaseModel):
    items: list[Skill]
```

### 第 2 步：加数据（`content/seed.py`）

```python
SKILLS = [
    {"name": "Vue 3 / 前端工程", "level": 92, "note": "组件、路由、动效、构建"},
    {"name": "FastAPI / Python", "level": 88, "note": "接口设计、异步任务、部署"},
    {"name": "视觉与动效", "level": 80, "note": "排版、配色、Canvas 粒子"},
    {"name": "数据与检索", "level": 70, "note": "SQL、向量库、RAG"},
]
```

### 第 3 步：加路由（新建 `api/skills.py`，再在 `main.py` 注册）

```python
# api/skills.py
from fastapi import APIRouter
from content.seed import SKILLS
from schemas import SkillList

router = APIRouter()

@router.get("/skills", response_model=SkillList)
def list_skills():
    return {"items": SKILLS}
```

```python
# main.py
from api import contact, diaries, health, profile, projects, skills   # 加 skills

app.include_router(skills.router, prefix="/api", tags=["skills"])     # 加一行
```

打开 `http://127.0.0.1:8000/docs`，新接口就在那里。

### 第 4 步：前端接上（`HomeView.vue`）

```js
// 删掉原来的 const SKILLS = [...]
const { data: skills } = useAsync(() => apiGet('/api/skills'), { items: [] })
onMounted(skills.run)   // 已经 import 了 onMounted 的话
```

```vue
<li v-for="skill in skills.items" :key="skill.name">
```

**注意**：`useAsync` 的 `data` 是 ref，模板里自动解包，所以写 `skills.items` 而不是 `skills.data.items`。

这次练习覆盖了完整闭环：**模型 → 数据 → 路由 → 注册 → 前端请求 → 渲染**。以后加任何资源都是这五步。

---

## 4.11 什么时候该接数据库

现在的数据在 `content/seed.py`，一切读写都在内存里：重启后端，`POST /api/contact` 的留言就没了。

**该接数据库的信号**：

- 留言必须持久化
- 日记要在后台写，不想每次改代码再构建
- 数据量超过几十条，翻页逻辑开始难受

**接的时候改哪里**：只改「数据从哪来」，**不改接口形状**。

```python
# 现在
from content.seed import PROJECTS

# 以后
from database import SessionLocal
from models import Project as ProjectModel

@router.get("/projects", response_model=ProjectPage)
def list_projects(limit: int = 12, offset: int = 0, featured: bool | None = None):
    db = SessionLocal()
    query = db.query(ProjectModel)
    if featured is not None:
        query = query.filter(ProjectModel.featured == featured)
    total = query.count()
    rows = query.offset(offset).limit(limit).all()
    db.close()
    return {"items": rows, "total": total}
```

前端的 `apiGet('/api/projects')`、`schemas.py`、`works` 页面的渲染逻辑——**一个字都不用改**。

这就是第 1 章说的「契约先行」的回报：换成数据库是内部实现，对外形状不变。

`requirements.txt` 里的 SQLAlchemy 和 PyMySQL 已经装好了，注释掉的两行就是为这一天准备的。

---

## 4.12 本章要点回顾

```text
1. 绑定 = 谁托管谁 + 形状一致
2. mount("/") 永远最后
3. 所有接口走 /api 前缀
4. schemas.py 是契约，不是文档
5. 分页参数一开始就上
6. 前端只写相对路径
7. 开发用代理抹平环境差异
8. 加接口 = 模型 → 数据 → 路由 → 注册 → 前端请求
9. 换数据库不动契约
```
