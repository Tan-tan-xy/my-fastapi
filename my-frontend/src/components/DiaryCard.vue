<script setup>
import { computed } from 'vue'

const props = defineProps({
  diary: { type: Object, required: true },
  index: { type: Number, default: 0 },
})

const parts = computed(() => {
  const [year, month, day] = props.diary.published_at.slice(0, 10).split('-')
  return { day, year, month }
})
</script>

<template>
  <RouterLink
    :to="`/diaries/${diary.id}`"
    class="diary"
    v-reveal="Math.min(index, 6) * 50"
  >
    <time class="diary__date">
      <span class="diary__day">{{ parts.day }}</span>
      <span class="diary__ym">{{ parts.year }} / {{ parts.month }}</span>
    </time>

    <div class="diary__main">
      <h3 class="diary__title">{{ diary.title }}</h3>
      <p class="diary__excerpt">{{ diary.excerpt }}</p>
    </div>

    <div class="diary__side">
      <span v-for="tag in diary.tags" :key="tag" class="chip">{{ tag }}</span>
      <span class="diary__arrow">→</span>
    </div>
  </RouterLink>
</template>

<style scoped>
.diary {
  position: relative;
  display: grid;
  grid-template-columns: 64px minmax(0, 1fr) auto;
  align-items: start;
  gap: 1.4rem;
  padding: 1.5rem 0.4rem;
  border-bottom: 1px solid rgba(168, 236, 255, 0.08);
  transition: background 0.5s, padding-left 0.5s;
}

.diary::before {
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

.diary:hover {
  background: rgba(168, 236, 255, 0.03);
  padding-left: 1rem;
}

.diary:hover::before {
  opacity: 1;
}

.diary__date {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
}

.diary__day {
  font-family: var(--font-mono);
  font-size: 1.45rem;
  line-height: 1;
  color: rgba(234, 244, 255, 0.9);
}

.diary__ym {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.16em;
  color: rgba(157, 178, 205, 0.5);
}

.diary__title {
  margin: 0;
  font-size: 1rem;
  font-weight: 500;
  letter-spacing: 0.06em;
  transition: color 0.3s;
}

.diary:hover .diary__title {
  color: #fff;
}

.diary__excerpt {
  margin-top: 0.5rem;
  font-size: 0.82rem;
  line-height: 1.8;
  color: rgba(157, 178, 205, 0.66);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.diary__side {
  display: flex;
  align-items: center;
  gap: 0.4rem;
}

.diary__arrow {
  margin-left: 0.6rem;
  font-size: 0.9rem;
  color: rgba(168, 236, 255, 0.4);
  transition: transform 0.4s, color 0.4s;
}

.diary:hover .diary__arrow {
  transform: translateX(5px);
  color: rgba(168, 236, 255, 0.9);
}

@media (max-width: 640px) {
  .diary {
    grid-template-columns: 52px minmax(0, 1fr);
    gap: 1rem;
  }

  .diary__side {
    grid-column: 2;
    justify-content: flex-start;
    margin-top: 0.6rem;
  }

  .diary__arrow {
    display: none;
  }
}
</style>
