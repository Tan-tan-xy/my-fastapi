/**
 * v-reveal —— 进入视口时淡入上浮。
 *
 *   <div v-reveal>...</div>
 *   <div v-reveal="120">...</div>   // 延迟 120ms，用来做错落
 *
 * 动画结束后会把 reveal 类摘掉，避免过渡/transform 一直压着组件自己的 hover 效果。
 */
const FADE_MS = 900

let observer

function getObserver() {
  if (observer) return observer
  observer = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue

        const el = entry.target
        const delay = Number(el.style.getPropertyValue('--reveal-delay') || '0ms')

        el.classList.add('is-visible')

        window.setTimeout(() => {
          el.classList.remove('reveal', 'is-visible')
          el.style.removeProperty('--reveal-delay')
        }, FADE_MS + delay + 120)

        observer.unobserve(el)
      }
    },
    { rootMargin: '0px 0px -12% 0px', threshold: 0.08 },
  )
  return observer
}

export default {
  mounted(el, binding) {
    el.classList.add('reveal')
    if (binding.value) el.style.setProperty('--reveal-delay', `${binding.value}ms`)
    getObserver().observe(el)
  },
  unmounted(el) {
    if (observer) observer.unobserve(el)
  },
}
