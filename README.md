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
│   ├── logs.py             #   GET  /api/logs、/api/logs/{id}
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
        │   ├── ProjectCard.vue    # 作品卡：悬停向下展开
        │   ├── LogCard.vue        # 日志行：悬停向下展开
        │   ├── StatePanel.vue     # 加载 / 失败 / 空态
        │   └── SiteFooter.vue
        └── views/
            ├── HomeView.vue       # 首屏滚轮吸附到「关于我」
            ├── WorksView.vue
            ├── LogsView.vue
            └── LogDetail.vue
```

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

> Vite 只监听 `localhost`（IPv6），别用 `127.0.0.1:5173`。

## 三、构建与部署

```powershell
cd D:\my-fastapi\my-frontend
npm run build          # 产物直接写进 D:\my-fastapi\static
cd ..
D:\my-fastapi\venv\Scripts\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000
```

打开 <http://127.0.0.1:8000> 就是完整站点。

> 路由用的是 **hash 模式**（`/#/logs/1`），所以任何静态托管方式刷新都不会 404。
> 想换成干净路径（`/logs/1`）：把 `router/index.js` 里的
> `createWebHashHistory` 改成 `createWebHistory`，并在 `main.py` 的静态挂载前加一条
> 回退到 `index.html` 的路由。

## 四、接口契约

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/health` | 健康检查，返回 `status` 与服务器时间 |
| GET | `/api/profile` | 站点主人信息（含 socials） |
| GET | `/api/projects?limit&offset&featured` | 作品分页，`featured=true` 只取精选 |
| GET | `/api/logs?limit&offset` | 日志分页（不含正文） |
| GET | `/api/logs/{id}` | 日志详情（含 `content_md`） |
| POST | `/api/contact` | 访客留言，201 + `{ ok, id }` |

全部 `snake_case`，分页统一 `{ items, total }`。

## 五、视觉与交互

- **配色**取自 `background.jpg` 的《鸣潮》主视觉：深空墨蓝 `#04060d` 打底，
  冰蓝 `#a8ecff` / 潮汐蓝 `#5cc8e8` 做光，紫罗兰 `#9c9cf7` 做过渡，
  香槟金 `#e6cb96` 只在 `PINNED` 这类小标记上点一下。
- **背景三层**：`background.jpg` 主视觉 → 暗角与径向光晕 → Canvas 光尘（桌面 88 颗 / 手机 32 颗）。
  检测到 `prefers-reduced-motion` 时只画一帧静态图。
- **圆角**：卡片 20px、HUD 面板 18px、状态块 18px、内嵌小卡 12px。
- **标志性元素**：1px 细描边、对角 L 形角标（`.corners`）、hover 斜向扫光（`.card::after`）、
  等宽大写小标签（`.eyebrow`）、极细进度条。
- **悬停展开**：作品卡和日志行默认收起，鼠标移上去用 `grid-template-rows: 0fr → 1fr`
  向下撑开，文字随后淡入；触屏设备（`@media (hover: none)`）直接常显。
- **首屏滚轮吸附**：首页在页面顶部向下滚一格，平滑滑到「关于我」那一屏；
  到了下面向上滚不做任何拦截（只在「顶部 + 向下滚」时触发一次）。
- **字体**：只用系统字体栈（中文几 MB，不做整包加载）。
- **滚动渐入**：`v-reveal` 用 IntersectionObserver + keyframes，
  动画结束自动摘类，不会压住组件自己的 hover 过渡。

## 六、常见改动入口

| 想改什么 | 改哪里 |
|---|---|
| 名字 / 简介 / 邮箱 / 社交链接 | `content/seed.py` 的 `PROFILE` |
| 作品列表 | `content/seed.py` 的 `PROJECTS` |
| 日志正文 | `content/seed.py` 的 `LOGS`（`content_md` 用空行分段） |
| 主题色 | `my-frontend/src/style.css` 顶部的 `@theme` |
| 圆角大小 | `style.css` 里 `.card` / `.hud` 的 `border-radius` |
| 技能条 | `HomeView.vue` 里的 `SKILLS` 常量 |
| 页面标题 / 描述 | `my-frontend/index.html` |

> 日志详情现在按「空行分段」渲染纯文本。要支持 Markdown：
> `npm i marked dompurify`，在 `LogDetail.vue` 的 `paragraphs` 处换成
> `DOMPurify.sanitize(marked.parse(...))` 再 `v-html`。

## 七、注意

- `static/` 是构建产物，只在 `npm run build` 时被整体覆盖，不要手动改。
- 现在数据在内存里，后端重启后 `POST /api/contact` 的留言会清空；
  接数据库时替换 `content/seed.py` 的读取方式即可，接口形状不用动。
- `node_modules/`、`dist/`、`venv/`、`__pycache__/` 不要提交到仓库。
