import { reactive } from 'vue'

import { apiGet } from '@/api/client'

/**
 * 站点级数据：进站时拉一次，导航栏、首页都从这里取。
 * 子页面（作品分页、日记详情）自己单独请求，避免一次拉太多。
 */
export const site = reactive({
  loading: true,
  error: '',
  profile: null,
  projects: [],
  projectTotal: 0,
  diaries: [],
  diaryTotal: 0,
})

export async function loadSite() {
  try {
    const [profile, projects, diaries] = await Promise.all([
      apiGet('/api/profile'),
      apiGet('/api/projects', { limit: 12 }),
      apiGet('/api/diaries', { limit: 6 }),
    ])
    site.profile = profile
    site.projects = projects.items
    site.projectTotal = projects.total
    site.diaries = diaries.items
    site.diaryTotal = diaries.total
  } catch (err) {
    site.error = err.message
  } finally {
    site.loading = false
  }
}
