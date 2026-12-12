<script setup>
import { computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'

import { apiGet } from '@/api/client'
import StatePanel from '@/components/StatePanel.vue'
import { useAsync } from '@/composables/useAsync'

const route = useRoute()

const { data: diary, loading, error, run } = useAsync(() =>
  apiGet(`/api/diaries/${route.params.id}`),
)

onMounted(run)

/* 正文按空行分段落渲染；要支持 Markdown 就在这里接 marked + DOMPurify */
const paragraphs = computed(() =>
  (diary.value?.content_md ?? '').split(/\n{2,}/).filter(Boolean),
)

const date = computed(() => {
  const [year, month, day] = (diary.value?.published_at ?? '').slice(0, 10).split('-')
  return `${year}.${month}.${day}`
})
</script>

<template>
  <section class="detail">
    <div class="shell detail__shell">
      <RouterLink to="/diaries" class="back">← 返回日记</RouterLink>

      <StatePanel v-if="loading || error" :loading="loading" :error="error" />

      <article v-else-if="diary" class="detail__article">
        <header class="head">
          <p class="eyebrow">// LOG · {{ date }}</p>
          <h1 class="head__title title-lit">{{ diary.title }}</h1>
          <div class="head__tags">
            <span v-for="tag in diary.tags" :key="tag" class="chip">{{ tag }}</span>
          </div>
        </header>

        <div class="rule detail__rule"></div>

        <div class="body">
          <p v-for="(text, index) in paragraphs" :key="index">{{ text }}</p>
        </div>

        <footer class="foot">
          <span class="foot__mark">END OF LOG</span>
          <RouterLink to="/diaries" class="btn">全部日记</RouterLink>
        </footer>
      </article>
    </div>
  </section>
</template>

<style scoped>
.detail {
  padding-top: 8.5rem;
  padding-bottom: 7rem;
}

.detail__shell {
  max-width: 860px;
}

.back {
  display: inline-block;
  margin-bottom: 2.6rem;
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.2em;
  color: rgba(157, 178, 205, 0.6);
  transition: color 0.3s;
}

.back:hover {
  color: #fff;
}

.head__title {
  margin-top: 1.2rem;
  font-size: clamp(1.7rem, 3.8vw, 2.6rem);
  font-weight: 600;
  line-height: 1.4;
  letter-spacing: 0.06em;
}

.head__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
  margin-top: 1.4rem;
}

.detail__rule {
  margin-block: 2.4rem;
}

.body {
  max-width: 42rem;
}

.body p {
  margin-bottom: 1.7rem;
  font-size: 0.95rem;
  line-height: 2.15;
  letter-spacing: 0.02em;
  color: rgba(226, 238, 250, 0.84);
}

.body p:first-child {
  font-size: 1.02rem;
  color: rgba(240, 248, 255, 0.95);
}

.body p:first-child::first-letter {
  font-size: 1.5rem;
  color: rgba(168, 236, 255, 0.9);
}

.foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1.4rem;
  margin-top: 2.6rem;
  padding-top: 1.8rem;
  border-top: 1px solid rgba(168, 236, 255, 0.08);
}

.foot__mark {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.3em;
  color: rgba(157, 178, 205, 0.4);
}
</style>
