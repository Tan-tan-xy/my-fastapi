<template>
  <div class="flex flex-col items-center justify-center h-screen bg-gray-100">
    <h1 class="text-3xl font-bold mb-6 text-gray-800">前后端联调测试</h1>
    
    <button 
      @click="fetchData" 
      class="px-6 py-3 bg-blue-500 rounded-full text-white hover:bg-blue-600 transition duration-300 shadow-lg"
    >
      点击调用后端 API
    </button>
    
    <p class="mt-8 text-green-600 text-xl font-medium">{{ message }}</p>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const message = ref('等待点击...')

const fetchData = async () => {
  message.value = '正在请求后端...'
  try {
    // 这里的地址是你本地后端跑起来的地址
    const res = await fetch('http://127.0.0.1:8000/api/data')
    const data = await res.json()
    message.value = data.message
  } catch (error) {
    message.value = '请求失败，请检查后端是否启动！'
    console.error(error)
  }
}
</script>