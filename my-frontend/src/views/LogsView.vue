<script setup>
import { computed, onMounted, ref } from 'vue'

import { apiGet } from '@/api/client'
import LogCard from '@/components/LogCard.vue'
import StatePanel from '@/components/StatePanel.vue'
import { useAsync } from '@/composables/useAsync'

const PAGE_SIZE = 8
const offset = ref(0)

const { data: page, loading, error, run } = useAsync(
  () => apiGet('/api/logs', { limit: PAGE_SIZE, offset: offset.value }),
  { items: [], total: 0 },
)

onMounted(run)

const pageCount = computed(() => Math.ceil(page.value.total / PAGE_SIZE) || 1)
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
        <p class="eyebrow">// DEV LOG</p>
        <h1 class="head__title title-lit">日志</h1>
        <p class="head__desc">
          这个全栈网页项目的开发进度：从空目录到四个页面，一版一版记下来。
        </p>
      </header>

      <div class="bar">
        <span class="bar__label">ENTRY / {{ String(page.total).padStart(2, '0') }}</span>
        <span class="bar__hint">悬停条目查看摘要</span>
      </div>

      <StatePanel
        v-if="loading || error || !page.items.length"
        :loading="loading"
        :error="error"
      />

      <div v-else class="list">
        <LogCard
          v-for="(log, index) in page.items"
          :key="log.id"
          :log="log"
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
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding-block: 1rem;
  margin-bottom: 0.6rem;
  border-top: 1px solid rgba(168, 236, 255, 0.08);
  border-bottom: 1px solid rgba(168, 236, 255, 0.08);
}

.bar__label {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.24em;
  color: rgba(168, 236, 255, 0.55);
}

.bar__hint {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.18em;
  color: rgba(157, 178, 205, 0.35);
}

.list {
  display: flex;
  flex-direction: column;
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
</style>
