<script setup>
import { computed } from 'vue'

const props = defineProps({
  log: { type: Object, required: true },
  index: { type: Number, default: 0 },
})

const parts = computed(() => {
  const [year, month, day] = props.log.published_at.slice(0, 10).split('-')
  return { year, month, day }
})
</script>

<template>
  <RouterLink
    :to="`/logs/${log.id}`"
    class="log"
    v-reveal="Math.min(index, 6) * 50"
  >
    <time class="log__date">
      <span class="log__day">{{ parts.day }}</span>
      <span class="log__ym">{{ parts.year }} / {{ parts.month }}</span>
    </time>

    <div class="log__main">
      <div class="log__top">
        <h3 class="log__title">{{ log.title }}</h3>
        <span class="log__hint">
          展开
          <i>⌄</i>
        </span>
      </div>

      <div class="log__reveal">
        <div class="log__reveal-inner">
          <p class="log__excerpt">{{ log.excerpt }}</p>

          <div class="log__foot">
            <span v-for="tag in log.tags" :key="tag" class="chip">{{ tag }}</span>
            <span class="log__more">阅读全文 <i>→</i></span>
          </div>
        </div>
      </div>
    </div>
  </RouterLink>
</template>

<style scoped>
.log {
  position: relative;
  display: grid;
  grid-template-columns: 64px minmax(0, 1fr);
  gap: 1.4rem;
  padding: 1.35rem 0.6rem;
  border-bottom: 1px solid rgba(168, 236, 255, 0.08);
  transition: background 0.5s, padding-left 0.5s;
}

.log::before {
  content: "";
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 1px;
  background: linear-gradient(
    180deg,
    transparent,
    rgba(168, 236, 255, 0.7),
    transparent
  );
  opacity: 0;
  transition: opacity 0.5s;
}

.log:hover {
  background: rgba(168, 236, 255, 0.03);
  padding-left: 1.2rem;
}

.log:hover::before {
  opacity: 1;
}

.log__date {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
}

.log__day {
  font-family: var(--font-mono);
  font-size: 1.45rem;
  line-height: 1;
  color: rgba(234, 244, 255, 0.9);
}

.log__ym {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.16em;
  color: rgba(157, 178, 205, 0.5);
}

.log__top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.log__title {
  margin: 0;
  font-size: 1rem;
  font-weight: 500;
  letter-spacing: 0.06em;
  transition: color 0.3s;
}

.log:hover .log__title {
  color: #fff;
}

.log__hint {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.22em;
  color: rgba(168, 236, 255, 0.4);
  transition: opacity 0.35s;
}

.log__hint i {
  display: inline-block;
  font-style: normal;
  transition: transform 0.45s cubic-bezier(0.16, 1, 0.3, 1);
}

.log:hover .log__hint {
  opacity: 0;
}

/* 向下展开：0fr → 1fr 可以平滑过渡，文字随后渐入 */
.log__reveal {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows 0.65s cubic-bezier(0.16, 1, 0.3, 1);
}

.log__reveal-inner {
  overflow: hidden;
  opacity: 0;
  transform: translateY(-8px);
  transition: opacity 0.45s ease 0.08s,
    transform 0.45s cubic-bezier(0.16, 1, 0.3, 1) 0.08s;
}

.log:hover .log__reveal,
.log:focus-visible .log__reveal {
  grid-template-rows: 1fr;
}

.log:hover .log__reveal-inner,
.log:focus-visible .log__reveal-inner {
  opacity: 1;
  transform: none;
}

.log__excerpt {
  margin-top: 0.7rem;
  font-size: 0.82rem;
  line-height: 1.85;
  color: rgba(157, 178, 205, 0.7);
}

.log__foot {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.4rem;
  margin-top: 0.8rem;
}

.log__more {
  margin-left: auto;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.2em;
  color: rgba(168, 236, 255, 0.55);
}

.log__more i {
  font-style: normal;
  opacity: 0.6;
}

@media (hover: none) {
  .log__reveal {
    grid-template-rows: 1fr;
  }

  .log__reveal-inner {
    opacity: 1;
    transform: none;
  }

  .log__hint {
    display: none;
  }
}

@media (max-width: 640px) {
  .log {
    grid-template-columns: 52px minmax(0, 1fr);
    gap: 1rem;
  }
}
</style>
