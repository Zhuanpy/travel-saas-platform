/**
 * 路由配置
 * 包含平台页面、租户公开页面、租户后台
 */
import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const routes = [
  // === 平台公共页面 ===
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/platform/Home.vue'),
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/auth/Login.vue'),
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/auth/Register.vue'),
  },

  // === 租户公开页面（访客可见）===
  {
    path: '/t/:slug',
    component: () => import('../layouts/TenantPublicLayout.vue'),
    children: [
      {
        path: '',
        name: 'TenantHome',
        component: () => import('../views/tenant/TenantHome.vue'),
      },
      {
        path: 'services',
        name: 'TenantServices',
        component: () => import('../views/tenant/TenantServices.vue'),
      },
      {
        path: 'contact',
        name: 'TenantContact',
        component: () => import('../views/tenant/TenantContact.vue'),
      },
    ],
  },

  // === 租户后台（需登录）===
  {
    path: '/t/:slug/dashboard',
    component: () => import('../layouts/DashboardLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: '',
        name: 'Dashboard',
        component: () => import('../views/tenant/Dashboard.vue'),
      },
    ],
  },

  // 404
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('../views/platform/NotFound.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// 导航守卫：检查登录状态
router.beforeEach((to, from, next) => {
  const auth = useAuthStore()
  if (to.meta.requiresAuth && !auth.isLoggedIn) {
    next({ name: 'Login', query: { redirect: to.fullPath } })
  } else {
    next()
  }
})

export default router
