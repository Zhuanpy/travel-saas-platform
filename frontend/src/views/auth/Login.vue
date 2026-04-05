<template>
  <div class="auth-page">
    <el-card class="auth-card">
      <h2>登录</h2>
      <el-form :model="form" @submit.prevent="handleLogin" label-position="top">
        <el-form-item label="邮箱">
          <el-input v-model="form.email" type="email" placeholder="your@email.com" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="form.password" type="password" placeholder="请输入密码" show-password />
        </el-form-item>
        <el-button type="primary" native-type="submit" :loading="loading" class="full-width">
          登录
        </el-button>
      </el-form>
      <p class="auth-link">
        还没有账号？<router-link to="/register">立即注册</router-link>
      </p>
    </el-card>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../../stores/auth'
import { ElMessage } from 'element-plus'

const router = useRouter()
const route = useRoute()
const auth = useAuthStore()
const loading = ref(false)

const form = reactive({ email: '', password: '' })

async function handleLogin() {
  loading.value = true
  try {
    const data = await auth.login(form.email, form.password)
    ElMessage.success('登录成功')
    // 跳转到租户后台或平台管理
    const redirect = route.query.redirect || (data.user.tenant_slug ? `/t/${data.user.tenant_slug}/dashboard` : '/')
    router.push(redirect)
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '登录失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: #f5f7fa;
}
.auth-card { width: 400px; padding: 20px; }
.auth-card h2 { text-align: center; margin-bottom: 24px; }
.full-width { width: 100%; }
.auth-link { text-align: center; margin-top: 16px; font-size: 14px; }
</style>
