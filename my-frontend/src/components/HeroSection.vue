<script setup>
import { computed } from 'vue'

import bgArt from '@/assets/background.jpg'

const props = defineProps({
  profile: { type: Object, required: true },
  stats: { type: Object, default: () => ({ works: 0, diaries: 0 }) },
})

const socials = computed(() => props.profile.socials ?? [])

const pad = (value) => String(value).padStart(2, '0')
</script>

<template>
  <section class="hero">
    <div class="hero__art" :style="{ backgroundImage: `url(${bgArt})` }"></div>
    <div class="hero__veil"></div>
    <div class="hero__bloom"></div>

    <div class="shell hero__inner">
      <div class="hero__copy">
        <p class="eyebrow hero__eyebrow rise">// RESONANCE ARCHIVE · 0127</p>

        <h1 class="hero__name title-lit rise" style="animation-delay: 0.08s">
          {{ profile.name }}
        </h1>

        <div class="hero__tagline rise" style="animation-delay: 0.16s">
          <span class="hero__tagline-bar"></span>
          <p>{{ profile.tagline }}</p>
        </div>

        <p class="hero__bio rise" style="animation-delay: 0.24s">
          {{ profile.bio }}
        </p>

        <div class="hero__actions rise" style="animation-delay: 0.32s">
          <RouterLink class="btn btn--solid" to="/works">进入作品集</RouterLink>
          <RouterLink class="btn" to="/diaries">翻阅日记</RouterLink>
        </div>

        <dl class="hero__stats rise" style="animation-delay: 0.4s">
          <div>
            <dd>{{ pad(stats.works) }}</dd>
            <dt>作品</dt>
          </div>
          <div>
            <dd>{{ pad(stats.diaries) }}</dd>
            <dt>日记</dt>
          </div>
          <div>
            <dd>{{ pad(socials.length) }}</dd>
            <dt>连接</dt>
          </div>
        </dl>
      </div>

      <aside class="hero__hud hud corners rise" style="animation-delay: 0.3s">
        <p class="hero__hud-head">
          <span class="hero__hud-dot"></span>
          RESONANCE PANEL
        </p>

        <dl class="hero__hud-rows">
          <div>
            <dt>ORIGIN</dt>
            <dd>{{ profile.location }}</dd>
          </div>
          <div>
            <dt>ACCESS</dt>
            <dd>{{ profile.email }}</dd>
          </div>
          <div>
            <dt>SIGNAL</dt>
            <dd class="hero__hud-bars">
              <i v-for="n in 8" :key="n"></i>
            </dd>
          </div>
        </dl>

        <div class="hero__hud-links">
          <a
            v-for="social in socials"
            :key="social.label"
            :href="social.url"
            target="_blank"
            rel="noreferrer"
          >
            {{ social.label }}
            <span>↗</span>
          </a>
        </div>
      </aside>
    </div>

    <div class="hero__scroll">
      <span>SCROLL</span>
      <i></i>
    </div>
  </section>
</template>

<style scoped>
.hero {
  position: relative;
  display: flex;
  align-items: center;
  min-height: 100svh;
  padding-top: 76px;
  padding-bottom: 4rem;
  overflow: hidden;
}

.hero__art {
  position: absolute;
  inset: -3% -3% 0;
  background-position: center 30%;
  background-size: cover;
  background-repeat: no-repeat;
  opacity: 0.9;
  filter: saturate(1.12) contrast(1.05);
  -webkit-mask-image: linear-gradient(180deg, #000 0%, #000 56%, transparent 97%);
  mask-image: linear-gradient(180deg, #000 0%, #000 56%, transparent 97%);
  animation: hero-drift 46s ease-in-out infinite alternate;
}

/* 左重右轻的压暗：左边留给字，右边把角色和蝶翼露出来 */
.hero__veil {
  position: absolute;
  inset: 0;
  background:
    linear-gradient(
      90deg,
      rgba(4, 6, 13, 0.96) 0%,
      rgba(4, 6, 13, 0.88) 30%,
      rgba(4, 6, 13, 0.5) 56%,
      rgba(4, 6, 13, 0.12) 76%,
      rgba(4, 6, 13, 0.5) 100%
    ),
    linear-gradient(
      180deg,
      rgba(4, 6, 13, 0.85) 0%,
      transparent 26%,
      transparent 62%,
      rgba(4, 6, 13, 0.96) 100%
    );
}

.hero__bloom {
  position: absolute;
  top: 44%;
  left: 6%;
  width: 48rem;
  height: 32rem;
  transform: translateY(-50%);
  background: radial-gradient(
    closest-side,
    rgba(92, 200, 232, 0.18),
    rgba(92, 200, 232, 0) 72%
  );
  filter: blur(28px);
  pointer-events: none;
}

.hero__inner {
  position: relative;
  z-index: 2;
  display: grid;
  gap: 3rem;
  align-items: center;
}

.hero__copy {
  max-width: 620px;
}

.hero__eyebrow {
  margin-bottom: 1.5rem;
}

.hero__name {
  margin: 0;
  font-size: clamp(3rem, 9vw, 7.4rem);
  font-weight: 600;
  line-height: 1.02;
  letter-spacing: 0.08em;
}

.hero__tagline {
  display: flex;
  align-items: center;
  gap: 0.9rem;
  margin-top: 1.6rem;
  font-size: clamp(1rem, 2vw, 1.2rem);
  letter-spacing: 0.3em;
  color: rgba(200, 232, 255, 0.78);
}

.hero__tagline-bar {
  width: 42px;
  height: 1px;
  background: linear-gradient(90deg, rgba(168, 236, 255, 0.9), transparent);
}

.hero__bio {
  max-width: 30rem;
  margin-top: 1.5rem;
  font-size: 0.95rem;
  line-height: 2;
  color: rgba(157, 178, 205, 0.86);
}

.hero__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.9rem;
  margin-top: 2.4rem;
}

.hero__stats {
  display: flex;
  gap: 2.6rem;
  margin-top: 3rem;
}

.hero__stats div {
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
}

.hero__stats dd {
  margin: 0;
  font-family: var(--font-mono);
  font-size: 1.5rem;
  color: rgba(232, 246, 255, 0.95);
  letter-spacing: 0.06em;
}

.hero__stats dt {
  font-size: 10px;
  letter-spacing: 0.34em;
  color: rgba(157, 178, 205, 0.55);
}

.hero__hud {
  display: none;
  padding: 1.5rem 1.6rem 1.2rem;
  align-self: end;
  margin-bottom: 2rem;
}

.hero__hud-head {
  display: flex;
  align-items: center;
  gap: 0.55rem;
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.32em;
  color: rgba(168, 236, 255, 0.7);
}

.hero__hud-dot {
  width: 4px;
  height: 4px;
  background: #5cc8e8;
  box-shadow: 0 0 10px #5cc8e8;
  animation: blink 2.4s ease-in-out infinite;
}

.hero__hud-rows {
  margin: 1rem 0 0;
  padding-top: 1rem;
  border-top: 1px solid rgba(168, 236, 255, 0.1);
}

.hero__hud-rows div {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding-block: 0.45rem;
}

.hero__hud-rows dt {
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.24em;
  color: rgba(157, 178, 205, 0.5);
}

.hero__hud-rows dd {
  margin: 0;
  font-size: 11px;
  letter-spacing: 0.06em;
  color: rgba(234, 244, 255, 0.85);
  text-align: right;
}

.hero__hud-bars {
  display: flex;
  gap: 3px;
}

.hero__hud-bars i {
  display: block;
  width: 12px;
  height: 4px;
  background: rgba(168, 236, 255, 0.75);
}

.hero__hud-bars i:nth-child(n + 6) {
  background: rgba(168, 236, 255, 0.2);
}

.hero__hud-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem 1.1rem;
  margin-top: 1rem;
  padding-top: 1rem;
  border-top: 1px solid rgba(168, 236, 255, 0.1);
}

.hero__hud-links a {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.16em;
  color: rgba(168, 236, 255, 0.62);
  transition: color 0.3s;
}

.hero__hud-links a span {
  opacity: 0.5;
}

.hero__hud-links a:hover {
  color: #fff;
}

.hero__scroll {
  position: absolute;
  left: 50%;
  bottom: 1.6rem;
  display: none;
  flex-direction: column;
  align-items: center;
  gap: 0.7rem;
  transform: translateX(-50%);
  font-family: var(--font-mono);
  font-size: 9px;
  letter-spacing: 0.4em;
  color: rgba(157, 178, 205, 0.5);
}

.hero__scroll i {
  position: relative;
  width: 1px;
  height: 46px;
  overflow: hidden;
  background: rgba(168, 236, 255, 0.14);
}

.hero__scroll i::after {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  width: 1px;
  height: 14px;
  background: linear-gradient(180deg, #a8ecff, transparent);
  animation: trace 2.6s ease-in-out infinite;
}

.rise {
  animation: rise 1s cubic-bezier(0.16, 1, 0.3, 1) both;
}

@keyframes rise {
  from {
    opacity: 0;
    transform: translateY(22px);
  }
  to {
    opacity: 1;
    transform: none;
  }
}

@keyframes hero-drift {
  from {
    transform: scale(1.02) translate3d(0, 0, 0);
  }
  to {
    transform: scale(1.08) translate3d(0, -1.2%, 0);
  }
}

@keyframes trace {
  0% {
    transform: translateY(-16px);
  }
  100% {
    transform: translateY(52px);
  }
}

@keyframes blink {
  0%,
  100% {
    opacity: 0.3;
  }
  50% {
    opacity: 1;
  }
}

@media (min-width: 1024px) {
  .hero__inner {
    grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.6fr);
    gap: 4rem;
  }

  .hero__hud {
    display: block;
  }

  .hero__scroll {
    display: flex;
  }
}
</style>
