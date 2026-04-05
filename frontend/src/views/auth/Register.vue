<template>
  <div class="auth-page">
    <el-card class="auth-card register-card">
      <h2>注册新公司</h2>
      <el-form :model="form" @submit.prevent="handleRegister" label-position="top">
        <el-divider content-position="left">公司信息</el-divider>
        <el-form-item label="公司名称" required>
          <el-input v-model="form.company_name" placeholder="如：Acme Travel Pte Ltd" />
        </el-form-item>
        <el-form-item label="公司标识 (URL)" required>
          <el-input v-model="form.company_slug" placeholder="如：acme-travel">
            <template #prepend>{{ baseUrl }}/t/</template>
          </el-input>
          <div class="slug-hint">只能包含小写字母、数字和连字符</div>
        </el-form-item>

        <el-divider content-position="left">管理员账号</el-divider>
        <el-form-item label="邮箱" required>
          <el-input v-model="form.email" type="email" placeholder="admin@company.com" />
        </el-form-item>
        <el-form-item label="姓名">
          <el-input v-model="form.username" placeholder="您的姓名" />
        </el-form-item>
        <el-form-item label="密码" required>
          <el-input v-model="form.password" type="password" placeholder="至少6位" show-password />
        </el-form-item>

        <el-button type="primary" native-type="submit" :loading="loading" class="full-width">
          注册并创建公司
        </el-button>
      </el-form>
      <p class="auth-link">
        已有账号？<router-link to="/login">立即登录</router-link>
      </p>
    </el-card>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../../stores/auth'
import { ElMessage } from 'element-plus'

const router = useRouter()
const auth = useAuthStore()
const loading = ref(false)
const baseUrl = window.location.origin

const form = reactive({
  email: '',
  password: '',
  username: '',
  company_name: '',
  company_slug: '',
})

async function handleRegister() {
  if (!form.company_name || !form.company_slug || !form.email || !form.password) {
    ElMessage.warning('请填写所有必填项')
    return
  }
  loading.value = true
  try {
    const data = await auth.register(form)
    ElMessage.success('注册成功！')
    router.push(`/t/${data.user.tenant_slug}/dashboard`)
  } catch (err) {
    ElMessage.error(err.response?.data?.detail || '注册失败')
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
.auth-card { padding: 20px; }
.register-card { width: 500px; }
.auth-card h2 { text-align: center; margin-bottom: 24px; }
.full-width { width: 100%; }
.auth-link { text-align: center; margin-top: 16px; font-size: 14px; }
.slug-hint { font-size: 12px; color: #909399; margin-top: 4px; }
</style>
