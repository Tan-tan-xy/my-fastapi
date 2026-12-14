<script setup>
import { computed, onMounted, ref } from 'vue'

import { apiGet } from '@/api/client'
import ProjectCard from '@/components/ProjectCard.vue'
import StatePanel from '@/components/StatePanel.vue'
import { useAsync } from '@/composables/useAsync'

const PAGE_SIZE = 6
const offset = ref(0)
const activeTag = ref('全部')

const { data: page, loading, error, run } = useAsync(
  () => apiGet('/api/projects', { limit: PAGE_SIZE, offset: offset.value }),
  { items: [], total: 0 },
)

onMounted(run)

const tags = computed(() => {
  const set = new Set()
  for (const item of page.value.items) item.tags.forEach((tag) => set.add(tag))
  return ['全部', ...set]
})

const visible = computed(() =>
  activeTag.value === '全部'
    ? page.value.items
    : page.value.items.filter((item) => item.tags.includes(activeTag.value)),
)

const pageCount = computed(
  () => Math.ceil(page.value.total / PAGE_SIZE) || 1,
)
const pageIndex = computed(() => Math.floor(offset.value / PAGE_SIZE) + 1)

function turn(delta) {
  offset.value = Math.max(0, offset.value + delta * PAGE_SIZE)
  run()
}
</script>

<template>
  <section class="page">
    <div class="shell">
      <header class="head">
        <p class="eyebrow">// WORKS ARCHIVE</p>
        <h1 class="head__title title-lit">作品档案</h1>
        <p class="head__desc">
          做过的项目、写过的小工具，以及那些还没上线的半成品。
        </p>
      </header>

      <div class="bar">
        <div class="tags">
          <button
            v-for="tag in tags"
            :key="tag"
            type="button"
            class="tag"
            :class="{ 'is-on': activeTag === tag }"
            @click="activeTag = tag"
          >
            {{ tag }}
          </button>
        </div>
        <span class="bar__count">共 {{ page.total }} 项</span>
      </div>

      <StatePanel v-if="loading || error || !visible.length" :loading="loading" :error="error" />

      <div v-else class="grid">
        <ProjectCard
          v-for="(project, index) in visible"
          :key="project.id"
          :project="project"
          :index="index"
        />
      </div>

      <div v-if="pageCount > 1" class="pager">
        <button type="button" :disabled="offset === 0" @click="turn(-1)">
          上一页
        </button>
        <span>{{ pageIndex }} / {{ pageCount }}</span>
        <button
          type="button"
          :disabled="offset + PAGE_SIZE >= page.total"
          @click="turn(1)"
        >
          下一页
        </button>
      </div>
    </div>
  </section>
</template>

<style scoped>
.page {
  padding-top: 8.5rem;
  padding-bottom: 7rem;
}

.head {
  margin-bottom: 2.6rem;
}

.head__title {
  margin-top: 1.2rem;
  font-size: clamp(2.2rem, 5vw, 3.4rem);
  font-weight: 600;
  letter-spacing: 0.12em;
}

.head__desc {
  margin-top: 1rem;
  max-width: 34rem;
  font-size: 0.9rem;
  line-height: 1.9;
  color: rgba(157, 178, 205, 0.7);
}

.bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding-block: 1.2rem;
  margin-bottom: 2rem;
  border-top: 1px solid rgba(168, 236, 255, 0.08);
  border-bottom: 1px solid rgba(168, 236, 255, 0.08);
}

.tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.tag {
  padding: 0.35rem 0.85rem;
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.16em;
  color: rgba(157, 178, 205, 0.7);
  border: 1px solid rgba(168, 236, 255, 0.12);
  transition: all 0.35s;
}

.tag:hover {
  color: #fff;
  border-color: rgba(168, 236, 255, 0.4);
}

.tag.is-on {
  color: #04060d;
  background: linear-gradient(120deg, #6fd3ec, #8f9cf4);
  border-color: transparent;
}

.bar__count {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.2em;
  color: rgba(157, 178, 205, 0.5);
}

.grid {
  display: grid;
  gap: 1.2rem;
  grid-template-columns: minmax(0, 1fr);
  align-items: start;
}

.pager {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.6rem;
  margin-top: 3.2rem;
}

.pager button {
  padding: 0.6rem 1.3rem;
  font-size: 11px;
  letter-spacing: 0.2em;
  color: rgba(234, 244, 255, 0.8);
  border: 1px solid rgba(168, 236, 255, 0.2);
  transition: border-color 0.35s, color 0.35s;
}

.pager button:hover:not(:disabled) {
  color: #fff;
  border-color: rgba(168, 236, 255, 0.6);
}

.pager button:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}

.pager span {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.24em;
  color: rgba(168, 236, 255, 0.6);
}

@media (min-width: 720px) {
  .grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (min-width: 1024px) {
  .grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}
</style>
