<script setup>
import { site } from '@/stores/site'
</script>

<template>
  <footer class="footer">
    <div class="shell footer__inner">
      <div class="footer__brand">
        <span class="footer__sigil"></span>
        <span>{{ site.profile?.name || '夜航星' }} · AI PLACE</span>
      </div>

      <div class="footer__meta">
        <span class="footer__status">
          <i></i>
          SYSTEM ONLINE
        </span>
        <span>© 2026</span>
        <span class="footer__stack">VUE 3 · FASTAPI</span>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.footer {
  position: relative;
  z-index: 10;
  border-top: 1px solid rgba(168, 236, 255, 0.08);
  background: rgba(4, 6, 13, 0.6);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}

.footer__inner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding-block: 1.8rem;
}

.footer__brand {
  display: flex;
  align-items: center;
  gap: 0.7rem;
  font-size: 11px;
  letter-spacing: 0.24em;
  color: rgba(157, 178, 205, 0.62);
}

.footer__sigil {
  width: 6px;
  height: 6px;
  border: 1px solid rgba(168, 236, 255, 0.6);
  transform: rotate(45deg);
}

.footer__meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 1.4rem;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.22em;
  color: rgba(157, 178, 205, 0.45);
}

.footer__status {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  color: rgba(168, 236, 255, 0.6);
}

.footer__status i {
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: #5cc8e8;
  box-shadow: 0 0 10px #5cc8e8;
  animation: pulse 2.6s ease-in-out infinite;
}

@keyframes pulse {
  0%,
  100% {
    opacity: 0.35;
  }
  50% {
    opacity: 1;
  }
}
</style>
