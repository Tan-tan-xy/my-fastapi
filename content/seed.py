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
    "location": "上海 · 临港",
    "email": "hello@example.com",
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

DIARIES = [
    {
        "id": 1,
        "title": "把颜色调成海的颜色",
        "excerpt": "第一次认真做配色，才发现“深蓝色界面”比想象中难得多……",
        "published_at": "2026-12-11",
        "tags": ["设计", "随笔"],
        "content_md": (
            "第一次认真做配色，才发现“深蓝色界面”比想象中难得多。\n\n"
            "深色不是把白底反过来。背景足够黑之后，所有的描边都会变脏，所有的文字都会发灰。"
            "真正让画面呼吸起来的，是那一层几乎看不见的冷光：极淡的青，落在边角上，像水汽。\n\n"
            "所以我把界面拆成三层：最深处的底色负责安静，中间的玻璃面板负责层次，"
            "最外面那一点点高光和角标负责让人知道你还在看它。\n\n"
            "有人问为什么不用纯白配纯黑，干净利落。因为干净利落是留给工具的，"
            "而我想留下一点海面的反光。"
        ),
    },
    {
        "id": 2,
        "title": "接口契约应该先写",
        "excerpt": "先定形状，再写实现。这条经验值了无数次夜……",
        "published_at": "2026-12-08",
        "tags": ["工程", "后端"],
        "content_md": (
            "先定形状，再写实现。这条经验值了无数次夜。\n\n"
            "当界面和数据同时开工时，最容易发生的事不是谁做错了，而是两边的假设不一样："
            "前端以为 tags 一定是数组，后端某天返回了 null；前端以为分页有 total，"
            "后端只给了 items。\n\n"
            "所以先冻结一份响应示例，让前端照着假数据把页面做成型，"
            "后端照着同一个形状把数据吐出来。联调那天，双方都只需要改一行。\n\n"
            "契约不是文档，是承诺。"
        ),
    },
    {
        "id": 3,
        "title": "深夜的服务器",
        "excerpt": "凌晨两点，机房的风扇声比任何白噪音都好睡……",
        "published_at": "2026-11-29",
        "tags": ["日常"],
        "content_md": (
            "凌晨两点，机房的风扇声比任何白噪音都好睡。\n\n"
            "上线前一天，我把所有日志翻了一遍，确认没有一行 traceback。"
            "然后关掉电脑，看着机箱上那颗小小的绿色指示灯，忽然觉得它像一颗很安静的星星。\n\n"
            "写代码这件事，大部分时间都很寂寞。但偶尔会有这么一刻，"
            "你写的东西正在某个地方亮着，替你把世界的一小块跑得很稳。\n\n"
            "就为这个。"
        ),
    },
    {
        "id": 4,
        "title": "关于动画的一点节制",
        "excerpt": "会动的东西越多，人越记不住任何一个……",
        "published_at": "2026-11-20",
        "tags": ["设计", "动效"],
        "content_md": (
            "会动的东西越多，人越记不住任何一个。\n\n"
            "最早做粒子背景时，屏幕上飘着两百多个光点，很好看，也很吵。"
            "后来压到八十个，把速度调慢一半，画面忽然有了呼吸感。\n\n"
            "动画不是炫技，是节奏。该快的地方快，该停的地方要敢停。"
            "一个页面里只留一个“惊喜”，其余的动效都退到背景里去，只负责让时间流动。"
        ),
    },
]

# 访客留言（POST /api/contact 写到这里，重启即清空）
MESSAGES: list[dict] = []
