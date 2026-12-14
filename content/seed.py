"""站点内容（假数据）。

现在全部放在内存里，改动这里刷新页面就能看到效果。
以后接 SQLAlchemy 时，只需要把这里的常量换成数据库查询，接口形状不用变。
"""

PROFILE = {
    "name": "夜航星",
    "avatar_url": "",
    "tagline": "在代码与星潮之间",
    "bio": (
        "白天写接口，夜里写故事。喜欢把复杂的东西收拾干净，"
        "也喜欢在深蓝色的界面里放一点会发光的小东西。"
    ),
    "location": "浙江 · 杭州",
    "email": "tanxy555@outlook.com",
    "socials": [
        {"label": "GitHub", "url": "https://github.com/your-name"},
        {"label": "Bilibili", "url": "https://space.bilibili.com/your-id"},
        {"label": "微博", "url": "https://weibo.com/your-id"},
    ],
}

PROJECTS = [
    {
        "id": 1,
        "title": "AI Place · 个人主页",
        "summary": "Vue3 + FastAPI 的个人站：鸣潮式深蓝氛围、Bento 卡片流、可扩展的接口契约。",
        "cover_url": None,
        "tags": ["Vue3", "FastAPI", "Tailwind"],
        "repo_url": "https://github.com/your-name/ai-place",
        "demo_url": None,
        "featured": True,
    },
    {
        "id": 2,
        "title": "实时语音转写工作台",
        "summary": "把会议音频流式送进模型，边听边出文字，结束后自动生成摘要。",
        "cover_url": None,
        "tags": ["FastAPI", "WebSocket", "Whisper"],
        "repo_url": "https://github.com/your-name/live-asr",
        "demo_url": None,
        "featured": True,
    },
    {
        "id": 3,
        "title": "长篇连载阅读器",
        "summary": "为写小说的人做的阅读端：章节、书签、阅读进度全部本地缓存。",
        "cover_url": None,
        "tags": ["Vue3", "IndexedDB"],
        "repo_url": "https://github.com/your-name/novel-reader",
        "demo_url": "https://example.com/app",
        "featured": True,
    },
    {
        "id": 4,
        "title": "知识库问答机器人",
        "summary": "把散落的文档、笔记收进向量库，用自然语言直接提问。",
        "cover_url": None,
        "tags": ["RAG", "pgvector", "LangChain"],
        "repo_url": "https://github.com/your-name/rag-notes",
        "demo_url": None,
        "featured": True,
    },
    {
        "id": 5,
        "title": "桌面星轨壁纸轮换器",
        "summary": "每天自动抓一张天文照片当壁纸，按时间切换昼夜色调。",
        "cover_url": None,
        "tags": ["Python", "Win32"],
        "repo_url": "https://github.com/your-name/star-wallpaper",
        "demo_url": None,
        "featured": False,
    },
    {
        "id": 6,
        "title": "接口监控看板",
        "summary": "把几十个内部接口的可用率和延迟画成一张图，出问题先看它。",
        "cover_url": None,
        "tags": ["FastAPI", "ECharts"],
        "repo_url": "https://github.com/your-name/api-board",
        "demo_url": None,
        "featured": False,
    },
]

# 日志 = 这个全栈网页项目的开发进度
LOGS = [
    {
        "id": 1,
        "title": "第一版跑通：从空目录到四个页面",
        "excerpt": "首页、作品、日志、详情全部能点开，接口数据在前端真实渲染，这一版算是站稳了……",
        "published_at": "2026-12-14",
        "tags": ["全栈", "前端"],
        "content_md": (
            "今天把最后一处样式收掉，四个页面全部能点开：首页、作品、日志、日志详情。"
            "所有数字、卡片、标签都来自 FastAPI 的接口，不是写死的假数据。\n\n"
            "前端这边定下来三件事：路由用 hash 模式，任何静态托管刷新都不会 404；"
            "背景拆成三层，主视觉、暗角光晕、Canvas 光尘各管一段；"
            "所有请求都走统一的 client.js，只写相对路径，开发期交给 vite 代理。\n\n"
            "后端只做一件事：把内容整理成约定的形状吐出来。"
            "PROFILE、PROJECTS、LOGS 三组数据先放内存，接口形状先冻结，"
            "等页面稳定了再换成数据库查询，前端一行都不用改。\n\n"
            "下一步是把悬停展开补上，再把这套东西从本地搬到服务器。"
        ),
    },
    {
        "id": 2,
        "title": "接口先行：六个端点定下来的那天",
        "excerpt": "先定形状再写实现，联调的时候双方都只改了一行……",
        "published_at": "2026-12-12",
        "tags": ["后端", "接口"],
        "content_md": (
            "这个项目一开始就决定先用接口形状把前后端钉死。"
            "六个端点：健康检查、站点信息、作品列表、日志列表、日志详情、访客留言。\n\n"
            "作品和日志都要分页，所以统一返回 { items, total }，"
            "参数统一 limit / offset；标签和社交链接先用 JSON 字段，不急着建关联表。"
            "这个量级的个人站，能少一层关联就少一层。\n\n"
            "每个响应都写进 Pydantic 模型，FastAPI 自动生成 /docs，"
            "前端拿示例照着接，谁都不用猜字段名。\n\n"
            "现在回头看，最省时间的不是写得快，是提前把宝押在契约上。"
            "页面先按契约做成型，后端照着契约填数据，联调那天只剩下改名这一件事。"
        ),
    },
    {
        "id": 3,
        "title": "把构建产物直接塞进 static",
        "excerpt": "vite 的 outDir 指到 ../static，FastAPI 挂载同一个目录，前后端同源，一次就跑通……",
        "published_at": "2026-12-10",
        "tags": ["部署", "构建"],
        "content_md": (
            "部署方案想过三种：前后端分开跑、上 Nginx 反代、或者干脆同源。"
            "个人站选了最省事的第三种：构建产物放进 static，FastAPI 直接托管。\n\n"
            "vite.config.js 里把 outDir 指到 ../static，emptyOutDir 打开，"
            "每次构建自动清空旧文件；后端最后一行 app.mount('/', StaticFiles(..., html=True))。"
            "注意挂载必须放在所有 /api 路由之后，写在前面会把接口全吞掉。\n\n"
            "好处是同源，没有跨域，前端所有请求都写相对路径 /api/...，"
            "开发时由 vite 代理转发到 8000，上线后连代理都不需要。\n\n"
            "顺手把 4K 的背景图压到 1920 宽，5.9 MB 变成 425 KB，首屏轻了不少。"
        ),
    },
    {
        "id": 4,
        "title": "动效的节制：从 200 个光点减到 88 个",
        "excerpt": "会动的东西越多，人越记不住任何一个。这版把粒子数量按设备给了……",
        "published_at": "2026-12-07",
        "tags": ["动效", "前端"],
        "content_md": (
            "最早做背景时屏幕上飘着两百多个光点，很好看，也很吵。"
            "压到八十几个、速度调慢一半之后，画面忽然有了呼吸感。\n\n"
            "这一版把粒子数量按设备能力给：桌面 88 颗，手机 32 颗；"
            "高分屏按 devicePixelRatio 放大画布再缩回来，线条才不糊。\n\n"
            "入场动效也做了减法：首屏只在挂载时跑一次，滚动渐入交给 IntersectionObserver，"
            "进过视口就取消监听，不再反复计算。\n\n"
            "最后补了 prefers-reduced-motion：用户开了「减少动态效果」，"
            "就只画一帧静态画面，不跑循环。这是礼貌，也是性能。"
        ),
    },
    {
        "id": 5,
        "title": "项目日志 00：先把要做什么写清楚",
        "excerpt": "动手之前先写清目标、边界和验收标准，比写完再改省一半时间……",
        "published_at": "2026-12-03",
        "tags": ["计划", "全栈"],
        "content_md": (
            "开工前先花一晚上写了建设方案，不是仪式感，是为了不在半路反复推倒。\n\n"
            "目标写得很具体：一个深蓝氛围的个人主页，前端能真实调用后端接口，"
            "并且给后续扩展留好契约。边界也写清楚了：第一版不做数据库、不做登录、不做后台。\n\n"
            "施工顺序拆成里程碑，每个里程碑带验收标准：环境能起、骨架能跳页、"
            "背景能动、首页成型、后端有数据、联调不断线、最后才是发布。\n\n"
            "现在回头看，这份方案最值钱的地方不是设计，是告诉我什么时候该停。"
        ),
    },
]

# 访客留言（POST /api/contact 写到这里，重启即清空）
MESSAGES: list[dict] = []
