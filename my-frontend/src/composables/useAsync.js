import { ref } from 'vue'

/**
 * 极简请求状态机：data / loading / error 三件套。
 *
 *   const { data, loading, error, run } = useAsync(() => apiGet('/api/profile'))
 *   onMounted(run)
 */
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
      loading.value = false
    }
  }

  return { data, loading, error, run }
}
