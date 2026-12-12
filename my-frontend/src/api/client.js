/**
 * 统一的后端访问层。
 *
 * 只写相对路径 /api/...：开发期由 vite 代理转发到 8000，
 * 生产环境前后端同源，直连即可。
 */

async function request(path, options = {}) {
  const res = await fetch(path, options)
  if (!res.ok) throw new Error(`HTTP ${res.status}`)
  return res.json()
}

function toQuery(params) {
  const entries = Object.entries(params).filter(
    ([, value]) => value !== undefined && value !== null && value !== '',
  )
  return new URLSearchParams(entries).toString()
}

export function apiGet(path, params = {}) {
  const query = toQuery(params)
  return request(query ? `${path}?${query}` : path)
}

export function apiPost(path, body) {
  return request(path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
}
