import { createRouter, createWebHashHistory } from 'vue-router'

/**
 * 用 hash 模式：URL 形如 /#/diaries/1
 * 好处是服务器不需要为前端路由做回退，直接 StaticFiles 托管就不会刷新 404。
 * 以后想换成干净路径，把 createWebHashHistory 换成 createWebHistory，
 * 再在 main.py 里给 "/" 之外加一条回退到 index.html 的路由即可。
 */
const routes = [
  { path: '/', name: 'home', component: () => import('@/views/HomeView.vue') },
  { path: '/works', name: 'works', component: () => import('@/views/WorksView.vue') },
  { path: '/diaries', name: 'diaries', component: () => import('@/views/DiariesView.vue') },
  {
    path: '/diaries/:id',
    name: 'diary',
    component: () => import('@/views/DiaryDetail.vue'),
  },
  { path: '/:pathMatch(.*)*', redirect: '/' },
]

export default createRouter({
  history: createWebHashHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})
