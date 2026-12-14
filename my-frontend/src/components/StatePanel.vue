<script setup>
defineProps({
  loading: Boolean,
  error: { type: String, default: '' },
  empty: Boolean,
})
</script>

<template>
  <div class="state">
    <template v-if="loading">
      <span class="state__dot"></span>
      <p>正在接入星潮信号…</p>
      <div class="state__bars">
        <i></i>
        <i></i>
        <i></i>
      </div>
    </template>

    <template v-else-if="error">
      <span class="state__dot is-error"></span>
      <p>信号中断 · {{ error }}</p>
      <p class="state__hint">检查后端是否在 8000 端口启动</p>
    </template>

    <template v-else>
      <span class="state__dot"></span>
      <p>此处尚未收录内容</p>
    </template>

    <slot />
  </div>
</template>

<style scoped>
.state {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.9rem;
  padding: 4.5rem 1rem;
  border: 1px dashed rgba(168, 236, 255, 0.14);
  border-radius: 18px;
  font-size: 0.82rem;
  letter-spacing: 0.16em;
  color: rgba(157, 178, 205, 0.7);
}

.state__dot {
  width: 5px;
  height: 5px;
  background: #5cc8e8;
  box-shadow: 0 0 12px #5cc8e8;
  animation: blink 1.8s ease-in-out infinite;
}

.state__dot.is-error {
  background: #e6a08f;
  box-shadow: 0 0 12px #e6a08f;
}

.state__hint {
  font-size: 10px;
  letter-spacing: 0.14em;
  color: rgba(157, 178, 205, 0.4);
}

.state__bars {
  display: flex;
  gap: 4px;
}

.state__bars i {
  width: 26px;
  height: 2px;
  background: rgba(168, 236, 255, 0.16);
  animation: sweep 1.6s ease-in-out infinite;
}

.state__bars i:nth-child(2) {
  animation-delay: 0.16s;
}

.state__bars i:nth-child(3) {
  animation-delay: 0.32s;
}

@keyframes blink {
  0%,
  100% {
    opacity: 0.25;
  }
  50% {
    opacity: 1;
  }
}

@keyframes sweep {
  0%,
  100% {
    background: rgba(168, 236, 255, 0.14);
  }
  50% {
    background: rgba(168, 236, 255, 0.55);
  }
}
</style>
