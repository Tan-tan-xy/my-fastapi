<script setup>
defineProps({
  index: { type: String, default: '01' },
  title: { type: String, required: true },
  en: { type: String, default: '' },
})
</script>

<template>
  <div v-reveal class="heading">
    <div class="heading__left">
      <span class="heading__index">{{ index }}</span>
      <div>
        <h2 class="heading__title">{{ title }}</h2>
        <p class="heading__en">{{ en }}</p>
      </div>
    </div>

    <span class="heading__line"></span>

    <slot />
  </div>
</template>

<style scoped>
.heading {
  display: flex;
  align-items: flex-end;
  gap: 1.4rem;
  margin-bottom: 2.6rem;
}

.heading__left {
  display: flex;
  align-items: baseline;
  gap: 0.9rem;
}

.heading__index {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.2em;
  color: rgba(168, 236, 255, 0.55);
}

.heading__index::before {
  content: "[";
  margin-right: 2px;
  opacity: 0.5;
}

.heading__index::after {
  content: "]";
  margin-left: 2px;
  opacity: 0.5;
}

.heading__title {
  margin: 0;
  font-size: clamp(1.35rem, 2.4vw, 1.75rem);
  font-weight: 500;
  letter-spacing: 0.16em;
}

.heading__en {
  margin-top: 0.4rem;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.36em;
  text-transform: uppercase;
  color: rgba(157, 178, 205, 0.45);
}

.heading__line {
  flex: 1;
  height: 1px;
  margin-bottom: 0.6rem;
  background: linear-gradient(
    90deg,
    rgba(168, 236, 255, 0.24),
    rgba(168, 236, 255, 0.02)
  );
}
</style>
