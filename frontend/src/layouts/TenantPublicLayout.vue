<template>
  <div class="tenant-public" :style="{ '--theme-color': tenant?.theme_color || '#1890ff' }">
    <!-- 租户公开页面顶部导航 -->
    <header class="tenant-header">
      <div class="header-inner">
        <div class="brand" @click="$router.push(`/t/${slug}`)">
          <img v-if="tenant?.logo_path" :src="tenant.logo_path" class="logo" alt="logo" />
          <span class="company-name">{{ tenant?.name || slug }}</span>
        </div>
        <nav class="nav-links">
          <router-link :to="`/t/${slug}`">Home</router-link>
          <router-link :to="`/t/${slug}/services`">Services</router-link>
          <router-link :to="`/t/${slug}/contact`">Contact</router-link>
        </nav>
      </div>
    </header>

    <!-- 页面内容 -->
    <main class="tenant-content">
      <router-view :tenant="tenant" />
    </main>

    <!-- 页脚 -->
    <footer class="tenant-footer">
      <p>&copy; {{ new Date().getFullYear() }} {{ tenant?.name }}. Powered by Travel SaaS Platform</p>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api'

const route = useRoute()
const slug = ref(route.params.slug)
const tenant = ref(null)

async function loadTenant() {
  try {
    const { data } = await api.get(`/t/${slug.value}`)
    tenant.value = data
  } catch (err) {
    console.error('加载租户信息失败', err)
  }
}

onMounted(loadTenant)
watch(() => route.params.slug, (newSlug) => {
  if (newSlug) {
    slug.value = newSlug
    loadTenant()
  }
})
</script>

<style scoped>
.tenant-header {
  background: var(--theme-color);
  color: white;
  padding: 0 24px;
  height: 60px;
}
.header-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 100%;
}
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
}
.logo { height: 36px; }
.company-name { font-size: 20px; font-weight: bold; }
.nav-links { display: flex; gap: 24px; }
.nav-links a { color: rgba(255,255,255,0.85); text-decoration: none; font-size: 15px; }
.nav-links a:hover,
.nav-links a.router-link-active { color: white; }
.tenant-content { min-height: calc(100vh - 120px); max-width: 1200px; margin: 0 auto; padding: 32px 24px; }
.tenant-footer { text-align: center; padding: 20px; color: #999; font-size: 13px; border-top: 1px solid #eee; }
</style>
