# AI Place · 个人主页

一个「鸣潮式深蓝氛围 + Apple 式排版 + Bento 卡片流」的个人主页。
前端 Vue 3（Vite + Tailwind v4），后端 FastAPI，构建产物直接由 `main.py` 挂在 `/` 上。

---

## 一、目录结构

```text
my-fastapi/
├── main.py                 # 后端入口：CORS → /api 路由 → 最后挂载 static
├── schemas.py              # Pydantic 数据模型（接口契约的唯一来源）
├── requirements.txt
├── api/                    # 按资源拆分的接口
│   ├── health.py           #   GET  /api/health
│   ├── profile.py          #   GET  /api/profile
│   ├── projects.py         #   GET  /api/projects
│   ├── diaries.py          #   GET  /api/diaries、/api/diaries/{id}
│   └── contact.py          #   POST /api/contact
├── content/
│   └── seed.py             # 站点内容（现在放内存，以后换成数据库查询）
├── static/                 # ★ 前端构建产物，由 main.py 托管，不要手改
└── my-frontend/            # ★ Vue 源码
    ├── vite.config.js      #   构建输出到 ../static，开发时 /api 代理到 8000
    ├── index.html
    └── src/
        ├── main.js
        ├── App.vue         # 背景层 + 导航 + 路由视图 + 页脚
        ├── style.css       # 主题变量 + 全局组件类（.card / .btn / .hud …）
        ├── api/client.js   # 统一请求封装
        ├── stores/site.js  # 站点级数据：进站只拉一次
        ├── router/index.js # hash 路由
        ├── directives/reveal.js   # v-reveal 滚动渐入
        ├── composables/useAsync.js
        ├── components/
        │   ├── WaveBackground.vue # 主视觉 + Canvas 光尘 + 颗粒
        │   ├── SiteNav.vue
        │   ├── HeroSection.vue    # 首屏大标题 + HUD 面板
        │   ├── SectionHeading.vue
        │   ├── ProjectCard.vue
        │   ├── DiaryCard.vue
        │   ├── StatePanel.vue     # 加载 / 失败 / 空态
        │   └── SiteFooter.vue
        └── views/
            ├── HomeView.vue
            ├── WorksView.vue
            ├── DiariesView.vue
            └── DiaryDetail.vue
```

## 学习文档（想搞懂为什么这么写）

`docs/` 下有四章教学，全部以本仓库代码为教材，带文件名和行号：

| 文件 | 内容 |
|---|---|
| [docs/00-导读.md](docs/00-导读.md) | 一次请求从浏览器到数据库的完整链路 |
| [docs/01-前端构建思路.md](docs/01-前端构建思路.md) | 从主视觉图到设计令牌、三层背景、Bento 栅格、组件切分 |
| [docs/02-注意事项与踩坑.md](docs/02-注意事项与踩坑.md) | 17 个「现象 / 原因 / 做法」的真实坑 |
| [docs/03-Vue-使用技巧.md](docs/03-Vue-使用技巧.md) | 组合式 API、computed、props、指令、composable、错误清单 |
| [docs/04-FastAPI-与前端绑定.md](docs/04-FastAPI-与前端绑定.md) | 托管方式、路由拆分、契约、CORS、加新接口实战 |

## 二、本地跑起来

开两个终端。

```powershell
# 终端 1 · 后端（http://127.0.0.1:8000）
D:\my-fastapi\venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000

# 终端 2 · 前端热更新（http://localhost:5173）
cd D:\my-fastapi\my-frontend
npm run dev
```

开发时前端把 `/api` 代理到 `127.0.0.1:8000`，所以代码里只写相对路径。
接口文档：<http://127.0.0.1:8000/docs>

## 三、构建与部署

```powershell
cd D:\my-fastapi\my-frontend
npm run build          # 产物直接写进 D:\my-fastapi\static
cd ..
D:\my-fastapi\venv\Scripts\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000
```

打开 <http://127.0.0.1:8000> 就是完整站点。

> 路由用的是 **hash 模式**（`/#/diaries/1`），所以任何静态托管方式刷新都不会 404。
> 想换成干净路径（`/diaries/1`）：把 `router/index.js` 里的
> `createWebHashHistory` 改成 `createWebHistory`，并在 `main.py` 的静态挂载前加一条
> 回退到 `index.html` 的路由。

## 四、接口契约

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/health` | 健康检查，返回 `status` 与服务器时间 |
| GET | `/api/profile` | 站点主人信息（含 socials） |
| GET | `/api/projects?limit&offset&featured` | 作品分页，`featured=true` 只取精选 |
| GET | `/api/diaries?limit&offset` | 日记分页（不含正文） |
| GET | `/api/diaries/{id}` | 日记详情（含 `content_md`） |
| POST | `/api/contact` | 访客留言，201 + `{ ok, id }` |

全部 `snake_case`，分页统一 `{ items, total }`。

## 五、视觉说明

- **配色**取自 `background.jpg` 的《鸣潮》主视觉：深空墨蓝 `#04060d` 打底，
  冰蓝 `#a8ecff` / 潮汐蓝 `#5cc8e8` 做光，紫罗兰 `#9c9cf7` 做过渡，
  香槟金 `#e6cb96` 只在 `PINNED` 这类小标记上点一下。
- **背景三层**：`background.jpg` 主视觉 → 暗角与径向光晕 → Canvas 光尘（桌面 88 颗 / 手机 32 颗）。
  检测到 `prefers-reduced-motion` 时只画一帧静态图。
- **标志性元素**：1px 细描边、对角 L 形角标（`.corners`）、hover 斜向扫光（`.card::after`）、
  等宽大写小标签（`.eyebrow`）、极细进度条。
- **字体**：只用系统字体栈（中文几 MB，不做整包加载）。
- **动效**：滚动进入视口才淡入（`v-reveal`），减少动态效果时全部关闭。

## 六、常见改动入口

| 想改什么 | 改哪里 |
|---|---|
| 名字 / 简介 / 邮箱 / 社交链接 | `content/seed.py` 的 `PROFILE` |
| 作品列表 | `content/seed.py` 的 `PROJECTS` |
| 日记正文 | `content/seed.py` 的 `DIARIES`（`content_md` 用空行分段） |
| 主题色 | `my-frontend/src/style.css` 顶部的 `@theme` |
| 技能条 | `HomeView.vue` 里的 `SKILLS` 常量 |
| 页面标题 / 描述 | `my-frontend/index.html` |

> 日记详情现在按「空行分段」渲染纯文本。要支持 Markdown：
> `npm i marked dompurify`，在 `DiaryDetail.vue` 的 `paragraphs` 处换成
> `DOMPurify.sanitize(marked.parse(...))` 再 `v-html`。

## 七、注意

- `static/` 是构建产物，只在 `npm run build` 时被整体覆盖，不要手动改。
- 现在数据在内存里，后端重启后 `POST /api/contact` 的留言会清空；
  接数据库时替换 `content/seed.py` 的读取方式即可，接口形状不用动。
- `node_modules/`、`dist/`、`venv/`、`__pycache__/` 不要提交到仓库。
