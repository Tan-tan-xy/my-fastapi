# 第 3 章 · Vue 3 使用技巧

> 只讲这套代码里真实用到的写法，每个都配「为什么」，外加一份常见错误清单。

---

## 3.1 心智模型：`<script setup>` 是一个「每次实例都重跑一遍」的函数

```vue
<!-- ProjectCard.vue -->
<script setup>
const props = defineProps({ project: Object, index: Number })
const hue = computed(() => HUES[props.index % HUES.length])
</script>
```

这段代码**不是**全局初始化，而是**每创建一个组件实例就跑一次**。

于是「声明式」的写法成立：

```js
const hue = computed(...)      // 声明「hue 是什么」，而不是「什么时候去更新 hue」
```

你永远不用写 `hue.value = ...`——输入变，输出自己变。这是 Vue 和 jQuery 时代最大的差别，也是新手最容易背道而驰的地方（写一堆 `watch` 手动同步）。

**判断自己有没有走偏**：如果代码里大量出现 `watch(() => a, () => { b.value = f(a.value) })`，那 `b` 应该改成 `computed`。

---

## 3.2 `ref` 还是 `reactive`：本项目两种都用了

| 场景 | 用什么 | 项目里的例子 |
|---|---|---|
| 单个值（数字、字符串、布尔、数组、对象皆可） | `ref` | 页面里的 `offset`、`loading`、`data` |
| 一坨**固定结构**、需要整体共享的状态 | `reactive` | `stores/site.js` 的 `site` |

```js
// stores/site.js:9
export const site = reactive({
  loading: true,
  profile: null,
  projects: [],
  projectTotal: 0,
})
```

`reactive` 的好处：访问时不用 `.value`，模板里 `site.profile.name` 直接读，一个字都不多。

**为什么不能全用 `reactive`**：

```js
const page = reactive({ items: [], total: 0 })
page = { items: [...], total: 10 }   // ❌ 直接赋值会丢掉响应性
```

`reactive` 对象不能整体替换，只能改属性。而 `ref` 可以 `data.value = 整个新对象`，所以「一次请求返回一整块数据」的场景用 `ref` 更顺手（这就是 `useAsync` 里 `data` 用 `ref` 的原因）。

**常见错误**：

```js
const count = ref(0)
console.log(count + 1)        // ❌ "[object Object]1"
console.log(count.value + 1)  // ✅
```

模板里不用 `.value`（Vue 自动解包），`<script>` 里必须用。

---

## 3.3 `computed`：把「算出来的东西」写成声明

[WorksView.vue:26](../my-frontend/src/views/WorksView.vue#L26)：

```js
const visible = computed(() =>
  activeTag.value === '全部'
    ? page.value.items
    : page.value.items.filter((item) => item.tags.includes(activeTag.value)),
)
```

三个好处：

1. **自动追踪依赖**：它知道自己用了 `activeTag` 和 `page`，这两个之一变了才重算。
2. **缓存**：模板因为别的原因重渲染时，依赖没变就直接用上次结果。
3. **可读**：模板里只写 `v-for="p in visible"`，不用在 HTML 里塞一行三元表达式。

**不要这样写**：

```js
const visible = () => page.value.items.filter(...)   // 普通函数：每次渲染都重跑
```

```vue
<div v-for="p in page.items.filter(x => x.tags.includes(tag))">  <!-- 同上，还更难看 -->
```

模板里出现 `()` 调用或复杂表达式，几乎都应该上移成 `computed`。

---

## 3.4 `props`：对象声明 + 默认值 + 单向数据流

```vue
<!-- HeroSection.vue:6 -->
const props = defineProps({
  profile: { type: Object, required: true },
  stats:   { type: Object, default: () => ({ works: 0, diaries: 0 }) },
})
```

两个细节：

- **对象/数组的默认值必须写成工厂函数** `() => ({...})`。直接写 `default: {}`，所有实例会共享同一个对象，一个组件改了别的全跟着变。
- **props 是只读的**。子组件不能 `props.project.title = 'x'`，Vue 会警告。需要派生值就用 `computed`：

```js
// ProjectCard.vue:12 —— 不改 props，只从它派生
const serial = computed(() => String(props.index + 1).padStart(2, '0'))
```

**传值的简写**：`v-bind` 同名时可以省成 `:`。

```vue
<ProjectCard v-for="(project, i) in visible" :project="project" :index="i" />
```

---

## 3.5 生命周期：只用两个，且都有事可做

本项目只用到 `onMounted` 和 `onBeforeUnmount`：

```js
// SiteNav.vue:25
onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => {
  window.removeEventListener('scroll', onScroll)
})
```

三个技巧：

1. **先手动调一次** `onScroll()`：挂载时页面可能已经在滚动位置（刷新后恢复位置），只靠监听会漏掉第一次。
2. **`{ passive: true }`**：告诉浏览器「这个回调不会 `preventDefault`」，滚动性能更好。
3. **成对**：加了就一定要在卸载时移除。

**不要在 `onMounted` 里做能在 `setup` 顶层做的事**。比如 `const items = ref([])` 直接写在顶层，不需要放 `onMounted`。

---

## 3.6 组件通信的四条路，本项目为什么选 store

| 方式 | 适用 | 本项目 |
|---|---|---|
| props 向下传 | 父子 | `HeroSection` 收 `profile` / `stats` |
| emit 向上抛 | 子改父 | 本项目几乎没用到（没有交互型子组件） |
| provide / inject | 深层嵌套，跨越很多层 | 未用 |
| 全局 store | 多处共享、跨路由 | ✅ `stores/site.js` |

`SiteNav`（在 `App.vue` 里）、`HomeView`（在 router-view 里）、`SiteFooter` 三者都要用 `profile`。它们不是父子关系，用 props 就得从 `App.vue` 一路往下传，中间每一层都要声明一遍。

用 store 之后：

```js
// 任何地方
import { site } from '@/stores/site'
site.profile.name
```

**什么时候不该用 store**：只有一个页面用的数据（比如 `WorksView` 的分页状态）。塞进全局 store 会让「上次翻到第 2 页」的状态一直留着，下次进来还是第 2 页——这是 bug，不是特性。

---

## 3.7 模板技巧：六个高频写法

```vue
<!-- 1. :class 对象语法：按条件加类 -->
<div class="nav" :class="{ 'is-solid': scrolled }">

<!-- 2. v-for 必须带 key，且不要用 index 当 key（列表会重排时会错乱） -->
<DiaryCard v-for="(diary, index) in page.items" :key="diary.id" :diary="diary" :index="index" />

<!-- 3. v-if vs v-show -->
<!--    v-if：真的销毁/重建，适合不常切换的（HUD 面板只在 lg 出现） -->
<!--    v-show：只是 display:none，适合频繁切换的（移动端菜单） -->
<transition name="drop"><div v-if="menuOpen" class="nav__panel">...</div></transition>

<!-- 4. 模板里做格式化，别在 JS 里预先拼字符串 -->
<time>{{ diary.published_at.slice(5) }}</time>

<!-- 5. 事件用 kebab 或简洁函数，不要写多行内联逻辑 -->
<button @click="menuOpen = !menuOpen">

<!-- 6. 属性绑定字符串模板 -->
<a :href="`mailto:${site.profile.email}`">
```

**一个必须知道的限制**：同一个元素上不要同时用 `v-if` 和 `v-for`（Vue 3 里 `v-if` 优先级更高，会拿不到循环变量）。本项目所有 `v-for` 都在 `v-if` 的外层元素上。

---

## 3.8 自定义指令：把「一次性 DOM 逻辑」抽出来

[directives/reveal.js](../my-frontend/src/directives/reveal.js) 全文只有 30 行，但包含了指令的全部要点：

```js
let observer                      // ① 模块级共享，而不是每个元素一个

function getObserver() {
  if (!observer) {
    observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue
          entry.target.classList.add('is-visible')
          observer.unobserve(entry.target)   // ② 触发一次就撤掉观察
        }
      },
      { rootMargin: '0px 0px -12% 0px', threshold: 0.08 },
    )
  }
  return observer
}

export default {
  mounted(el, binding) {
    el.classList.add('reveal')
    if (binding.value) el.style.transitionDelay = `${binding.value}ms`  // ③ 传参做错落
    getObserver().observe(el)
  },
  unmounted(el) {
    if (observer) observer.unobserve(el)   // ④ 卸载时清理
  },
}
```

用法：

```vue
<div v-reveal>...</div>
<article v-reveal="80">...</article>   <!-- 延迟 80ms，做错落 -->
```

`rootMargin: '0px 0px -12% 0px'` 的意思是「视口底部往上收 12% 才算进入」，这样元素刚露头不会立刻出现，而是等它更像「进入了画面」才动。这是一个很小的参数，但对「高级感」贡献很大。

**指令 vs 组件怎么选**：需要操作 DOM 本身（加类、观察尺寸、初始化第三方库）→ 指令；需要有自己的模板和数据 → 组件。

---

## 3.9 路由技巧

```js
// router/index.js:10
const routes = [
  { path: '/', name: 'home', component: () => import('@/views/HomeView.vue') },
  { path: '/diaries/:id', name: 'diary', component: () => import('@/views/DiaryDetail.vue') },
  { path: '/:pathMatch(.*)*', redirect: '/' },   // 兜底：乱输地址回首页
]
```

四个要点：

1. **`() => import(...)`**：每个页面单独打包，首屏更小（见第 2 章坑 5）。
2. **`:id` 动态段**：在页面里取用 `const route = useRoute()`，然后 `route.params.id`（[DiaryDetail.vue:11](../my-frontend/src/views/DiaryDetail.vue#L11)）。
3. **`scrollBehavior: () => ({ top: 0 })`**：切页自动回到顶部。不写的话，从长列表点进详情会停在半中间。
4. **兜底路由**：`/:pathMatch(.*)*` 匹配所有未定义路径，跳回首页，避免白屏。

**跳转用 `<RouterLink>` 而不是 `<a>`**：`<a href>` 会触发整页刷新，Vue 应用重新初始化；`<RouterLink>` 是内部跳转，只换组件。本项目的日记卡片、导航、按钮全是 `RouterLink`。

---

## 3.10 Composable：把「一套可复用的响应式逻辑」打包

[composables/useAsync.js](../my-frontend/src/composables/useAsync.js) 只有 25 行，但解决了三件事：

```js
export function useAsync(loader, initial = null) {
  const data = ref(initial)
  const loading = ref(true)
  const error = ref('')

  async function run() {
    loading.value = true
    error.value = ''
    try {
      data.value = await loader()
    } catch (err) {
      error.value = err.message
    } finally {
      loading.value = false      // ① 无论成功失败都要收尾
    }
  }

  return { data, loading, error, run }
}
```

调用方：

```js
const { data: page, loading, error, run } = useAsync(
  () => apiGet('/api/projects', { limit: PAGE_SIZE, offset: offset.value }),
  { items: [], total: 0 },
)
onMounted(run)
```

三个要点：

1. **`finally` 里收 `loading`**：如果只在 `try` 后写，请求一失败 `loading` 永远是 `true`，页面卡在骨架屏。
2. **传函数而不是传 Promise**：`() => apiGet(...)` 是「怎么取」，可以重复执行（翻页时再 `run()` 一次）。直接传 Promise 就只能执行一次。
3. **`initial` 兜底**：`data` 初始是 `{ items: [], total: 0 }`，模板里 `page.items` 在第一次渲染时就不会报错，不用到处写 `?.`。

**composable 的判断标准**：一段代码同时用了 `ref`/`computed` 并且可以被多个组件复用 → 抽成 `useXxx()`。只用一次就别抽，直接写在组件里。

---

## 3.11 常见错误清单

| 错误 | 结果 | 正确写法 |
|---|---|---|
| 解构 props | `const { title } = props` 后 `title` 不再响应 | 用 `props.title`，或 `toRef(props, 'title')` |
| `ref` 忘写 `.value` | 拿到的是 ref 对象 | 脚本里永远 `.value`，模板里不写 |
| 用 `index` 当 `key` | 列表增删时组件状态错位 | 用 `item.id` |
| `v-if` 和 `v-for` 同元素 | 拿不到循环变量 | 外层套一个 `<template v-for>` 或反转顺序 |
| 直接改父组件传的 props | 控制台警告，数据源不唯一 | `emit` 出去让父改，或在本组件 `computed` 派生 |
| `watch` 里做纯计算 | 多余的一轮渲染 | 改成 `computed` |
| `await` 写错地方 | 顶层 `await` 会让整个应用挂起 | 放 `onMounted` 的生命周期函数里 |
| 忘了 `catch` | 界面白屏且无提示 | `try/catch` 或 `.catch()`，把错误放进 `error` 状态 |

---

## 3.12 性能清单

- **`v-for` 的 `key` 用稳定 id**，不要用 index
- **页面级懒加载**：`() => import()`
- **`v-show` 换 `v-if`**：频繁开关的用前者
- **模板里不写函数调用**：`computed` 提前算好
- **大列表分页**：本项目 `limit/offset` 后端分页，比前端 `slice` 一万条再渲染靠谱
- **`<style scoped>`**：默认作用域隔离，避免样式互相污染；需要影响子组件用 `:deep()`
- **不要在 `setup` 顶层做重活**：那会在每个实例上各跑一次
