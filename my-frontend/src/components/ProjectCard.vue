<script setup>
import { computed } from 'vue'

const props = defineProps({
  project: { type: Object, required: true },
  index: { type: Number, default: 0 },
})

/* 每个项目换一个色相，卡片排在一起才有深浅错落 */
const HUES = [196, 214, 242, 268, 186, 206]

const hue = computed(() => HUES[props.index % HUES.length])
const serial = computed(() => String(props.index + 1).padStart(2, '0'))
</script>

<template>
  <article class="project card" v-reveal="Math.min(index, 5) * 70">
    <div class="project__visual" :style="{ '--hue': hue }">
      <span class="project__no">{{ serial }}</span>
      <span class="project__frame"></span>
      <span class="project__glow"></span>
    </div>

    <div class="project__body">
      <div class="project__top">
        <h3 class="project__title">{{ project.title }}</h3>
        <span v-if="project.featured" class="project__pin">PINNED</span>
        <span class="project__caret" aria-hidden="true">⌄</span>
      </div>

      <div class="project__reveal">
        <div class="project__reveal-inner">
          <p class="project__summary">{{ project.summary }}</p>

          <div class="project__tags">
            <span v-for="tag in project.tags" :key="tag" class="chip">{{ tag }}</span>
          </div>

          <div class="project__links">
            <a
              v-if="project.repo_url"
              :href="project.repo_url"
              target="_blank"
              rel="noreferrer"
            >
              源码 <span>↗</span>
            </a>
            <a
              v-if="project.demo_url"
              :href="project.demo_url"
              target="_blank"
              rel="noreferrer"
            >
              演示 <span>↗</span>
            </a>
          </div>
        </div>
      </div>
    </div>
  </article>
</template>

<style scoped>
.project {
  display: flex;
  flex-direction: column;
}

.project__visual {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  border-bottom: 1px solid rgba(168, 236, 255, 0.1);
  background:
    radial-gradient(
      110% 100% at 12% 0%,
      hsl(var(--hue) 88% 62% / 0.32),
      transparent 58%
    ),
    radial-gradient(
      90% 80% at 92% 100%,
      hsl(calc(var(--hue) + 34) 82% 58% / 0.16),
      transparent 62%
    ),
    linear-gradient(150deg, hsl(var(--hue) 52% 16%), #04060d 78%);
  transition: transform 0.9s cubic-bezier(0.16, 1, 0.3, 1);
}

.project:hover .project__visual {
  transform: scale(1.035);
}

.project__visual::before {
  content: "";
  position: absolute;
  inset: 0;
  background-image: repeating-linear-gradient(
    115deg,
    rgba(168, 236, 255, 0.06) 0 1px,
    transparent 1px 9px
  );
}

.project__no {
  position: absolute;
  right: 1.2rem;
  bottom: 0.4rem;
  font-family: var(--font-mono);
  font-size: 4.4rem;
  line-height: 1;
  letter-spacing: 0.02em;
  color: rgba(234, 244, 255, 0.09);
}

.project__frame {
  position: absolute;
  top: 1rem;
  left: 1rem;
  width: 16px;
  height: 16px;
  border-top: 1px solid rgba(168, 236, 255, 0.5);
  border-left: 1px solid rgba(168, 236, 255, 0.5);
}

.project__glow {
  position: absolute;
  inset: 0;
  opacity: 0;
  background: radial-gradient(
    70% 60% at 30% 20%,
    rgba(168, 236, 255, 0.22),
    transparent 70%
  );
  transition: opacity 0.7s;
}

.project:hover .project__glow {
  opacity: 1;
}

.project__body {
  position: relative;
  z-index: 1;
  display: flex;
  flex: 1;
  flex-direction: column;
  padding: 1.35rem 1.5rem 1.2rem;
}

.project__top {
  display: flex;
  align-items: center;
  gap: 0.7rem;
}

.project__title {
  flex: 1 1 auto;
  margin: 0;
  font-size: 1rem;
  font-weight: 500;
  letter-spacing: 0.08em;
}

.project__pin {
  font-family: var(--font-mono);
  font-size: 8px;
  letter-spacing: 0.24em;
  color: rgba(230, 203, 150, 0.8);
  border: 1px solid rgba(230, 203, 150, 0.3);
  padding: 0.15rem 0.4rem;
}

.project__caret {
  font-size: 0.8rem;
  line-height: 1;
  color: rgba(168, 236, 255, 0.4);
  transition: transform 0.45s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.35s;
}

.project:hover .project__caret {
  transform: rotate(180deg);
  opacity: 0.7;
}

/* 向下展开：0fr → 1fr 平滑撑开，文字渐入 */
.project__reveal {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows 0.65s cubic-bezier(0.16, 1, 0.3, 1);
}

.project__reveal-inner {
  overflow: hidden;
  opacity: 0;
  transform: translateY(-8px);
  transition: opacity 0.45s ease 0.08s,
    transform 0.45s cubic-bezier(0.16, 1, 0.3, 1) 0.08s;
}

.project:hover .project__reveal,
.project:focus-within .project__reveal {
  grid-template-rows: 1fr;
}

.project:hover .project__reveal-inner,
.project:focus-within .project__reveal-inner {
  opacity: 1;
  transform: none;
}

.project__summary {
  margin-top: 0.8rem;
  font-size: 0.82rem;
  line-height: 1.85;
  color: rgba(157, 178, 205, 0.72);
}

.project__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.35rem;
  margin-top: 1rem;
}

.project__links {
  display: flex;
  gap: 1.2rem;
  margin-top: 1.1rem;
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.18em;
  color: rgba(168, 236, 255, 0.62);
}

.project__links a {
  transition: color 0.3s;
}

.project__links a span {
  opacity: 0.5;
}

.project__links a:hover {
  color: #fff;
}

@media (hover: none) {
  .project__reveal {
    grid-template-rows: 1fr;
  }

  .project__reveal-inner {
    opacity: 1;
    transform: none;
  }

  .project__caret {
    display: none;
  }
}
</style>
