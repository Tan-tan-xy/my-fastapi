<script setup>
import { onMounted } from 'vue'

import SiteFooter from '@/components/SiteFooter.vue'
import SiteNav from '@/components/SiteNav.vue'
import WaveBackground from '@/components/WaveBackground.vue'
import { loadSite } from '@/stores/site'

onMounted(loadSite)
</script>

<template>
  <div class="app">
    <WaveBackground />
    <SiteNav />

    <main class="app__main">
      <router-view v-slot="{ Component }">
        <transition name="page" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>

    <SiteFooter />
  </div>
</template>

<style scoped>
.app {
  position: relative;
  min-height: 100vh;
}

.app__main {
  position: relative;
  z-index: 10;
}
</style>
