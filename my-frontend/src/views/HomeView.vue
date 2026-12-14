<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'

import HeroSection from '@/components/HeroSection.vue'
import LogCard from '@/components/LogCard.vue'
import SectionHeading from '@/components/SectionHeading.vue'
import StatePanel from '@/components/StatePanel.vue'
import { site } from '@/stores/site'

/* 技能暂时写在前端常量里，以后想后台维护就加一个 /api/skills */
const SKILLS = [
  { name: 'Vue 3 / 前端工程', level: 92, note: '组件、路由、动效、构建' },
  { name: 'FastAPI / Python', level: 88, note: '接口设计、异步任务、部署' },
  { name: '视觉与动效', level: 80, note: '排版、配色、Canvas 粒子' },
  { name: '数据与检索', level: 70, note: 'SQL、向量库、RAG' },
]

const profile = computed(() => site.profile)
const featured = computed(() =>
  site.projects.filter((item) => item.featured).slice(0, 2),
)
const latest = computed(() => site.logs.slice(0, 3))
const stats = computed(() => ({
  works: site.projectTotal,
  logs: site.logTotal,
}))

/* ─── 滚轮吸附 ────────────────────────────────────────────
   在首屏向下滚一格，自动平滑滑到「关于我」那一屏；
   到了下面再往上滚不做任何拦截（只在页面顶部、且向下滚时响应）。
*/
const aboutRef = ref(null)
let armed = true
let rearmTimer = 0

function onWheel(event) {
  if (!armed || event.deltaY <= 0) return
  if (window.scrollY > 8) return

  const about = aboutRef.value
  if (!about) return

  armed = false
  event.preventDefault()

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  const top = about.getBoundingClientRect().top + window.scrollY - 76
  window.scrollTo({ top, behavior: reduced ? 'auto' : 'smooth' })

  clearTimeout(rearmTimer)
  rearmTimer = window.setTimeout(() => {
    armed = true
  }, 1400)
}

onMounted(() => window.addEventListener('wheel', onWheel, { passive: false }))
onBeforeUnmount(() => {
  window.removeEventListener('wheel', onWheel)
  clearTimeout(rearmTimer)
})
</script>

<template>
  <div class="home">
    <HeroSection v-if="profile" :profile="profile" :stats="stats" />

    <div v-else class="home__boot">
      <div class="shell">
        <StatePanel :loading="site.loading" :error="site.error" />
      </div>
    </div>

    <template v-if="profile">
      <section id="about" ref="aboutRef" class="section">
        <div class="shell">
          <SectionHeading index="01" title="关于我" en="PROFILE / SIGNAL" />

          <div class="bento">
            <article v-reveal class="card bento__about pad">
              <p class="eyebrow">// 001 BIO</p>
              <p class="about__bio">{{ profile.bio }}</p>

              <div class="about__now">
                <span class="about__now-label">NOW</span>
                <p>这个站正在收尾：前端在补交互细节，后端准备把内存数据换成 SQLite。</p>
              </div>

              <dl class="about__meta">
                <div>
                  <dt>位置</dt>
                  <dd>{{ profile.location }}</dd>
                </div>
                <div>
                  <dt>邮箱</dt>
                  <dd>
                    <a :href="`mailto:${profile.email}`">{{ profile.email }}</a>
                  </dd>
                </div>
                <div>
                  <dt>状态</dt>
                  <dd>开放合作 · 远程</dd>
                </div>
              </dl>
            </article>

            <article v-reveal="80" class="card bento__skills pad">
              <p class="eyebrow">// 002 SKILLS</p>
              <ul class="skills">
                <li v-for="skill in SKILLS" :key="skill.name">
                  <div class="skills__head">
                    <span>{{ skill.name }}</span>
                    <em>{{ skill.level }}</em>
                  </div>
                  <div class="skills__track">
                    <i :style="{ width: `${skill.level}%` }"></i>
                  </div>
                  <p class="skills__note">{{ skill.note }}</p>
                </li>
              </ul>
            </article>

            <article v-reveal class="card bento__works pad">
              <div class="cardhead">
                <p class="eyebrow">// 003 SELECTED WORKS</p>
                <RouterLink to="/works" class="more">全部作品 →</RouterLink>
              </div>

              <div class="minis">
                <div
                  v-for="(project, index) in featured"
                  :key="project.id"
                  class="mini"
                >
                  <span class="mini__no">0{{ index + 1 }}</span>
                  <div>
                    <h3 class="mini__title">{{ project.title }}</h3>
                    <p class="mini__summary">{{ project.summary }}</p>
                    <div class="mini__tags">
                      <span
                        v-for="tag in project.tags"
                        :key="tag"
                        class="chip"
                        >{{ tag }}</span
                      >
                    </div>
                  </div>
                </div>
              </div>
            </article>

            <article v-reveal="80" class="card bento__logs pad">
              <div class="cardhead">
                <p class="eyebrow">// 004 LOG</p>
                <RouterLink to="/logs" class="more">全部 →</RouterLink>
              </div>

              <ul class="logs">
                <li v-for="log in latest" :key="log.id">
                  <RouterLink :to="`/logs/${log.id}`">
                    <time>{{ log.published_at.slice(5) }}</time>
                    <span>{{ log.title }}</span>
                  </RouterLink>
                </li>
              </ul>
            </article>

            <article v-reveal class="card bento__contact pad">
              <div>
                <p class="eyebrow">// 005 CONTACT</p>
                <h3 class="contact__title">有话想说，直接写信给我。</h3>
                <a class="contact__mail" :href="`mailto:${profile.email}`">
                  {{ profile.email }}
                </a>
              </div>

              <div class="contact__links">
                <a
                  v-for="social in profile.socials"
                  :key="social.label"
                  :href="social.url"
                  target="_blank"
                  rel="noreferrer"
                >
                  {{ social.label }}
                  <span>↗</span>
                </a>
              </div>
            </article>
          </div>
        </div>
      </section>

      <section class="section section--last">
        <div class="shell">
          <SectionHeading index="02" title="最近在写" en="LATEST LOG" />
          <div class="latest">
            <LogCard
              v-for="(log, index) in latest"
              :key="log.id"
              :log="log"
              :index="index"
            />
          </div>
        </div>
      </section>
    </template>
  </div>
</template>

<style scoped>
.home__boot {
  display: flex;
  align-items: center;
  min-height: 100svh;
  padding-top: 76px;
}

.section {
  position: relative;
  padding-block: 4.5rem;
}

.section--last {
  padding-bottom: 7rem;
}

.pad {
  padding: 1.7rem 1.8rem;
}

.bento {
  display: grid;
  gap: 1rem;
  grid-template-columns: minmax(0, 1fr);
}

.cardhead {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  margin-bottom: 1.4rem;
}

.more {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.2em;
  color: rgba(168, 236, 255, 0.55);
  transition: color 0.3s;
}

.more:hover {
  color: #fff;
}

/* ── 关于 ── */
.about__bio {
  margin-top: 1.4rem;
  font-size: 0.95rem;
  line-height: 2;
  color: rgba(234, 244, 255, 0.82);
}

.about__now {
  margin-top: 1.5rem;
  padding: 0.85rem 1rem;
  border-left: 1px solid rgba(168, 236, 255, 0.28);
  border-radius: 0 10px 10px 0;
  background: linear-gradient(90deg, rgba(168, 236, 255, 0.05), transparent);
}

.about__now-label {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.28em;
  color: rgba(230, 203, 150, 0.75);
}

.about__now p {
  margin-top: 0.4rem;
  font-size: 0.8rem;
  line-height: 1.8;
  color: rgba(157, 178, 205, 0.7);
}

.about__meta {
  display: grid;
  gap: 0.75rem;
  margin-top: 1.4rem;
  padding-top: 1.4rem;
  border-top: 1px solid rgba(168, 236, 255, 0.08);
}

.about__meta div {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 1rem;
}

.about__meta dt {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.26em;
  color: rgba(157, 178, 205, 0.5);
}

.about__meta dd {
  margin: 0;
  font-size: 12px;
  color: rgba(234, 244, 255, 0.82);
}

/* ── 技能 ── */
.skills {
  display: flex;
  flex-direction: column;
  gap: 1.35rem;
  margin: 1.4rem 0 0;
  padding: 0;
  list-style: none;
}

.skills__head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 1rem;
  font-size: 12px;
  letter-spacing: 0.1em;
  color: rgba(234, 244, 255, 0.86);
}

.skills__head em {
  font-family: var(--font-mono);
  font-style: normal;
  font-size: 10px;
  color: rgba(168, 236, 255, 0.6);
}

.skills__track {
  height: 2px;
  margin-top: 0.55rem;
  background: rgba(168, 236, 255, 0.1);
  border-radius: 999px;
  overflow: hidden;
}

.skills__track i {
  display: block;
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, #5cc8e8, #9c9cf7);
  box-shadow: 0 0 12px rgba(92, 200, 232, 0.6);
}

.skills__note {
  margin-top: 0.5rem;
  font-size: 10px;
  letter-spacing: 0.1em;
  color: rgba(157, 178, 205, 0.5);
}

/* ── 精选作品 ── */
.minis {
  display: grid;
  gap: 1rem;
}

.mini {
  display: flex;
  gap: 1rem;
  padding: 1.1rem 1.2rem;
  border: 1px solid rgba(168, 236, 255, 0.1);
  border-radius: 12px;
  background: rgba(168, 236, 255, 0.02);
}

.mini__no {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.18em;
  color: rgba(168, 236, 255, 0.5);
}

.mini__title {
  margin: 0;
  font-size: 0.9rem;
  font-weight: 500;
  letter-spacing: 0.06em;
}

.mini__summary {
  margin-top: 0.45rem;
  font-size: 0.78rem;
  line-height: 1.8;
  color: rgba(157, 178, 205, 0.68);
}

.mini__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.3rem;
  margin-top: 0.7rem;
}

/* ── 日志快捷列表 ── */
.logs {
  margin: 0;
  padding: 0;
  list-style: none;
}

.logs a {
  display: grid;
  grid-template-columns: 52px minmax(0, 1fr);
  gap: 1rem;
  padding-block: 0.85rem;
  border-bottom: 1px solid rgba(168, 236, 255, 0.07);
  transition: padding-left 0.4s;
}

.logs a:hover {
  padding-left: 0.5rem;
}

.logs time {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.12em;
  color: rgba(168, 236, 255, 0.5);
}

.logs span {
  font-size: 0.82rem;
  letter-spacing: 0.06em;
  color: rgba(234, 244, 255, 0.8);
}

/* ── 最近在写 ── */
.latest {
  display: flex;
  flex-direction: column;
  border-top: 1px solid rgba(168, 236, 255, 0.08);
}

/* ── 联系 ── */
.bento__contact {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.6rem;
}

.contact__title {
  margin-top: 1rem;
  font-size: clamp(1.2rem, 2.4vw, 1.6rem);
  font-weight: 500;
  letter-spacing: 0.1em;
}

.contact__mail {
  display: inline-block;
  margin-top: 0.8rem;
  font-family: var(--font-mono);
  font-size: 12px;
  letter-spacing: 0.14em;
  color: rgba(168, 236, 255, 0.85);
  border-bottom: 1px solid rgba(168, 236, 255, 0.3);
  padding-bottom: 2px;
}

.contact__links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem;
}

.contact__links a {
  padding: 0.5rem 1rem;
  font-size: 11px;
  letter-spacing: 0.16em;
  color: rgba(234, 244, 255, 0.8);
  border: 1px solid rgba(168, 236, 255, 0.16);
  border-radius: 10px;
  transition: border-color 0.35s, color 0.35s, box-shadow 0.35s;
}

.contact__links a span {
  opacity: 0.45;
}

.contact__links a:hover {
  color: #fff;
  border-color: rgba(168, 236, 255, 0.55);
  box-shadow: 0 0 22px -10px rgba(92, 200, 232, 0.9);
}

@media (min-width: 900px) {
  .bento {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }

  .bento__about {
    grid-column: span 2;
  }

  .bento__works {
    grid-column: span 2;
  }

  .bento__contact {
    grid-column: span 3;
  }

  .minis {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
</style>
