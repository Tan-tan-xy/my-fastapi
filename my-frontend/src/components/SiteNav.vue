<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'

import { site } from '@/stores/site'

const route = useRoute()
const scrolled = ref(false)
const menuOpen = ref(false)

const links = [
  { to: '/', label: '首页', en: 'HOME' },
  { to: '/works', label: '作品', en: 'WORKS' },
  { to: '/diaries', label: '日记', en: 'DIARIES' },
]

function isActive(to) {
  return to === '/' ? route.path === '/' : route.path.startsWith(to)
}

function onScroll() {
  scrolled.value = window.scrollY > 24
}

onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})

onBeforeUnmount(() => {
  window.removeEventListener('scroll', onScroll)
})
</script>

<template>
  <header class="nav" :class="{ 'is-solid': scrolled }">
    <div class="shell nav__inner">
      <RouterLink to="/" class="brand" @click="menuOpen = false">
        <span class="brand__sigil"></span>
        <span class="brand__text">
          <strong>{{ site.profile?.name || '夜航星' }}</strong>
          <em>AI · PLACE</em>
        </span>
      </RouterLink>

      <nav class="nav__links">
        <RouterLink
          v-for="link in links"
          :key="link.to"
          :to="link.to"
          class="nav__link"
          :class="{ 'is-active': isActive(link.to) }"
        >
          <span class="nav__link-cn">{{ link.label }}</span>
          <span class="nav__link-en">{{ link.en }}</span>
        </RouterLink>
      </nav>

      <div class="nav__right">
        <a
          v-if="site.profile"
          class="nav__mail"
          :href="`mailto:${site.profile.email}`"
        >
          联系
        </a>

        <button
          class="nav__burger"
          type="button"
          :aria-expanded="menuOpen"
          aria-label="展开菜单"
          @click="menuOpen = !menuOpen"
        >
          <span></span>
          <span></span>
        </button>
      </div>
    </div>

    <transition name="drop">
      <div v-if="menuOpen" class="nav__panel">
        <RouterLink
          v-for="link in links"
          :key="link.to"
          :to="link.to"
          class="nav__panel-link"
          :class="{ 'is-active': isActive(link.to) }"
          @click="menuOpen = false"
        >
          <span>{{ link.label }}</span>
          <em>{{ link.en }}</em>
        </RouterLink>
      </div>
    </transition>
  </header>
</template>

<style scoped>
.nav {
  position: fixed;
  inset: 0 0 auto;
  z-index: 50;
  border-bottom: 1px solid transparent;
  transition: background 0.5s, border-color 0.5s, backdrop-filter 0.5s;
}

.nav.is-solid {
  background: rgba(4, 6, 13, 0.72);
  border-bottom-color: rgba(168, 236, 255, 0.12);
  backdrop-filter: blur(20px) saturate(140%);
  -webkit-backdrop-filter: blur(20px) saturate(140%);
}

.nav__inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 76px;
}

.brand {
  display: flex;
  align-items: center;
  gap: 0.85rem;
}

.brand__sigil {
  width: 9px;
  height: 9px;
  border: 1px solid rgba(168, 236, 255, 0.75);
  background: rgba(168, 236, 255, 0.18);
  box-shadow: 0 0 14px rgba(92, 200, 232, 0.85);
  transform: rotate(45deg);
  animation: breathe 4.5s ease-in-out infinite;
}

.brand__text {
  display: flex;
  flex-direction: column;
  gap: 0.15rem;
}

.brand__text strong {
  font-size: 14px;
  font-weight: 500;
  letter-spacing: 0.28em;
}

.brand__text em {
  font-family: var(--font-mono);
  font-size: 8px;
  font-style: normal;
  letter-spacing: 0.34em;
  color: rgba(157, 178, 205, 0.55);
}

.nav__links {
  display: none;
  gap: 2.4rem;
}

.nav__link {
  position: relative;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.nav__link-cn {
  font-size: 13px;
  letter-spacing: 0.24em;
  color: rgba(234, 244, 255, 0.64);
  transition: color 0.35s;
}

.nav__link-en {
  font-family: var(--font-mono);
  font-size: 8px;
  letter-spacing: 0.3em;
  color: rgba(157, 178, 205, 0.4);
}

.nav__link::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -7px;
  height: 1px;
  width: 0;
  background: linear-gradient(90deg, rgba(168, 236, 255, 0.95), transparent);
  transition: width 0.45s cubic-bezier(0.16, 1, 0.3, 1);
}

.nav__link:hover .nav__link-cn,
.nav__link.is-active .nav__link-cn {
  color: #fff;
}

.nav__link:hover::after,
.nav__link.is-active::after {
  width: 100%;
}

.nav__right {
  display: flex;
  align-items: center;
  gap: 0.9rem;
}

.nav__mail {
  display: none;
  padding: 0.55rem 1.15rem;
  font-size: 12px;
  letter-spacing: 0.22em;
  color: rgba(234, 244, 255, 0.85);
  border: 1px solid rgba(168, 236, 255, 0.24);
  transition: border-color 0.35s, box-shadow 0.35s, color 0.35s;
}

.nav__mail:hover {
  color: #fff;
  border-color: rgba(168, 236, 255, 0.7);
  box-shadow: 0 0 24px -8px rgba(92, 200, 232, 0.8);
}

.nav__burger {
  display: flex;
  flex-direction: column;
  gap: 5px;
  padding: 0.5rem 0.2rem;
}

.nav__burger span {
  display: block;
  width: 22px;
  height: 1px;
  background: rgba(234, 244, 255, 0.8);
}

.nav__panel {
  border-top: 1px solid rgba(168, 236, 255, 0.1);
  background: rgba(4, 6, 13, 0.94);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
}

.nav__panel-link {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  padding: 1rem 1.5rem;
  border-bottom: 1px solid rgba(168, 236, 255, 0.06);
  font-size: 14px;
  letter-spacing: 0.22em;
  color: rgba(234, 244, 255, 0.72);
}

.nav__panel-link em {
  font-family: var(--font-mono);
  font-size: 9px;
  font-style: normal;
  letter-spacing: 0.3em;
  color: rgba(157, 178, 205, 0.45);
}

.nav__panel-link.is-active {
  color: #fff;
  background: rgba(168, 236, 255, 0.05);
}

.drop-enter-active,
.drop-leave-active {
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.drop-enter-from,
.drop-leave-to {
  opacity: 0;
  transform: translateY(-8px);
}

@keyframes breathe {
  0%,
  100% {
    opacity: 0.55;
    box-shadow: 0 0 10px rgba(92, 200, 232, 0.5);
  }
  50% {
    opacity: 1;
    box-shadow: 0 0 18px rgba(92, 200, 232, 0.95);
  }
}

@media (min-width: 1024px) {
  .nav__links {
    display: flex;
  }

  .nav__mail {
    display: inline-block;
  }

  .nav__burger {
    display: none;
  }
}
</style>
