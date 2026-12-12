<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'

import backgroundUrl from '@/assets/background.jpg'

/* 背景分三层：主视觉图 → 暗角遮罩 → Canvas 光尘。
   粒子数按设备给，开了「减少动态效果」就只画一帧静态图。 */

const canvasRef = ref(null)

const PALETTE = [
  [168, 236, 255],
  [92, 200, 232],
  [156, 156, 247],
  [230, 203, 150],
]

let ctx
let frameId = 0
let motes = []
let width = 0
let height = 0

function makeMotes() {
  const count = window.innerWidth < 768 ? 32 : 88
  motes = Array.from({ length: count }, () => ({
    x: Math.random() * width,
    y: Math.random() * height,
    radius: Math.random() * 1.5 + 0.4,
    vx: (Math.random() - 0.5) * 0.12,
    vy: -(Math.random() * 0.22 + 0.04),
    alpha: Math.random() * 0.45 + 0.12,
    phase: Math.random() * Math.PI * 2,
    twinkle: Math.random() * 0.0012 + 0.0004,
    color: PALETTE[Math.floor(Math.random() * PALETTE.length)],
  }))
}

function resize() {
  const canvas = canvasRef.value
  if (!canvas) return

  const dpr = Math.min(window.devicePixelRatio || 1, 2)
  width = canvas.clientWidth
  height = canvas.clientHeight
  canvas.width = width * dpr
  canvas.height = height * dpr
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0)
  makeMotes()
}

function drawMotes(time) {
  ctx.clearRect(0, 0, width, height)

  for (const mote of motes) {
    mote.x += mote.vx
    mote.y += mote.vy

    if (mote.y < -12) {
      mote.y = height + 12
      mote.x = Math.random() * width
    }
    if (mote.x < -12) mote.x = width + 12
    if (mote.x > width + 12) mote.x = -12

    const [r, g, b] = mote.color
    const flicker = 0.55 + Math.sin(time * mote.twinkle + mote.phase) * 0.45
    const glow = ctx.createRadialGradient(
      mote.x,
      mote.y,
      0,
      mote.x,
      mote.y,
      mote.radius * 7,
    )
    glow.addColorStop(0, `rgba(${r}, ${g}, ${b}, ${mote.alpha * flicker})`)
    glow.addColorStop(1, `rgba(${r}, ${g}, ${b}, 0)`)

    ctx.fillStyle = glow
    ctx.beginPath()
    ctx.arc(mote.x, mote.y, mote.radius * 7, 0, Math.PI * 2)
    ctx.fill()
  }
}

function loop(time) {
  drawMotes(time)
  frameId = requestAnimationFrame(loop)
}

onMounted(() => {
  const canvas = canvasRef.value
  ctx = canvas.getContext('2d')
  resize()

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  if (reduced) {
    drawMotes(0)
  } else {
    frameId = requestAnimationFrame(loop)
  }

  window.addEventListener('resize', resize)
})

onBeforeUnmount(() => {
  cancelAnimationFrame(frameId)
  window.removeEventListener('resize', resize)
})
</script>

<template>
  <div class="stage" aria-hidden="true">
    <div
      class="stage__art"
      :style="{ backgroundImage: `url(${backgroundUrl})` }"
    ></div>
    <div class="stage__veil"></div>
    <canvas ref="canvasRef" class="stage__canvas"></canvas>
    <div class="stage__grain"></div>
  </div>
</template>

<style scoped>
.stage {
  position: fixed;
  inset: 0;
  z-index: 0;
  overflow: hidden;
  background: #04060d;
  pointer-events: none;
}

/* 主视觉：极慢的推近，让静止的图有呼吸 */
.stage__art {
  position: absolute;
  inset: -6%;
  background-position: center 34%;
  background-size: cover;
  background-repeat: no-repeat;
  opacity: 0.2;
  filter: saturate(1.18) contrast(1.05);
  animation: drift 52s ease-in-out infinite alternate;
}

.stage__veil {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(70% 55% at 18% 22%, rgba(92, 200, 232, 0.16), transparent 68%),
    radial-gradient(60% 50% at 82% 12%, rgba(156, 156, 247, 0.14), transparent 70%),
    radial-gradient(120% 80% at 50% 120%, rgba(4, 6, 13, 1), transparent 62%),
    linear-gradient(180deg, rgba(4, 6, 13, 0.74), rgba(4, 6, 13, 0.94));
}

.stage__canvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

/* 极细颗粒，去掉大色块的塑料感 */
.stage__grain {
  position: absolute;
  inset: 0;
  opacity: 0.05;
  mix-blend-mode: overlay;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
}

@keyframes drift {
  from {
    transform: scale(1.02) translate3d(0, 0, 0);
  }
  to {
    transform: scale(1.11) translate3d(-1.5%, -1%, 0);
  }
}
</style>
