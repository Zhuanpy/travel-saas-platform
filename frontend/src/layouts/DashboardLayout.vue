<template>
  <el-container class="dashboard-layout">
    <!-- 侧边栏 -->
    <el-aside width="220px" class="sidebar">
      <div class="sidebar-logo">
        <h3>{{ auth.user?.username || 'Dashboard' }}</h3>
      </div>
      <el-menu :router="true" :default-active="$route.path" class="sidebar-menu">
        <el-menu-item :index="`/t/${slug}/dashboard`">
          <el-icon><Odometer /></el-icon>
          <span>Dashboard</span>
        </el-menu-item>
        <el-sub-menu index="business">
          <template #title>
            <el-icon><Briefcase /></el-icon>
            <span>Business</span>
          </template>
          <el-menu-item :index="`/t/${slug}/dashboard/projects`">Projects</el-menu-item>
          <el-menu-item :index="`/t/${slug}/dashboard/flights`">Flights</el-menu-item>
          <el-menu-item :index="`/t/${slug}/dashboard/visa`">Visa</el-menu-item>
          <el-menu-item :index="`/t/${slug}/dashboard/tours`">Tours</el-menu-item>
        </el-sub-menu>
        <el-sub-menu index="finance">
          <template #title>
            <el-icon><Money /></el-icon>
            <span>Finance</span>
          </template>
          <el-menu-item :index="`/t/${slug}/dashboard/invoices`">Invoices</el-menu-item>
          <el-menu-item :index="`/t/${slug}/dashboard/receipts`">Receipts</el-menu-item>
        </el-sub-menu>
        <el-menu-item :index="`/t/${slug}/dashboard/settings`" v-if="auth.isTenantAdmin">
          <el-icon><Setting /></el-icon>
          <span>Settings</span>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <!-- 主内容区 -->
    <el-container>
      <el-header class="topbar">
        <div class="topbar-right">
          <span class="user-name">{{ auth.user?.email }}</span>
          <el-button text @click="handleLogout">Logout</el-button>
        </div>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()
const slug = route.params.slug

function handleLogout() {
  auth.logout()
  router.push('/login')
}
</script>

<style scoped>
.dashboard-layout { min-height: 100vh; }
.sidebar { background: #001529; }
.sidebar-logo { color: white; text-align: center; padding: 20px 0; border-bottom: 1px solid #0d2137; }
.sidebar-menu { border-right: none; background: #001529; }
:deep(.el-menu) { background-color: #001529; }
:deep(.el-menu-item),
:deep(.el-sub-menu__title) { color: rgba(255,255,255,0.65); }
:deep(.el-menu-item:hover),
:deep(.el-sub-menu__title:hover) { color: white; }
:deep(.el-menu-item.is-active) { color: #409eff; background: #000c17; }
.topbar {
  background: white;
  border-bottom: 1px solid #eee;
  display: flex;
  align-items: center;
  justify-content: flex-end;
}
.topbar-right { display: flex; align-items: center; gap: 12px; }
.user-name { font-size: 14px; color: #666; }
</style>
