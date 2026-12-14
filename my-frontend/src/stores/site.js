import { reactive } from 'vue'

import { apiGet } from '@/api/client'

/**
 * 站点级数据：进站时拉一次，导航栏、首页都从这里取。
 * 子页面（作品分页、日志详情）自己单独请求，避免一次拉太多。
 */
export const site = reactive({
  loading: true,
  error: '',
  profile: null,
  projects: [],
  projectTotal: 0,
  logs: [],
  logTotal: 0,
})

export async function loadSite() {
  try {
    const [profile, projects, logs] = await Promise.all([
      apiGet('/api/profile'),
      apiGet('/api/projects', { limit: 12 }),
      apiGet('/api/logs', { limit: 6 }),
    ])
    site.profile = profile
    site.projects = projects.items
    site.projectTotal = projects.total
    site.logs = logs.items
    site.logTotal = logs.total
  } catch (err) {
    site.error = err.message
  } finally {
    site.loading = false
  }
}
