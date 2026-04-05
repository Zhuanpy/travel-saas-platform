<template>
  <div class="home-page">
    <header class="hero">
      <div class="container">
        <h1>Travel SaaS Platform</h1>
        <p class="subtitle">专业旅游行业管理系统，为旅行社提供一站式 SaaS 解决方案</p>
        <div class="hero-actions">
          <el-button type="primary" size="large" @click="$router.push('/register')">
            免费注册
          </el-button>
          <el-button size="large" @click="$router.push('/login')">
            登录
          </el-button>
        </div>
      </div>
    </header>

    <section class="features container">
      <h2>核心功能</h2>
      <el-row :gutter="24">
        <el-col :span="8" v-for="feature in features" :key="feature.title">
          <el-card shadow="hover" class="feature-card">
            <el-icon :size="40" :color="feature.color">
              <component :is="feature.icon" />
            </el-icon>
            <h3>{{ feature.title }}</h3>
            <p>{{ feature.desc }}</p>
          </el-card>
        </el-col>
      </el-row>
    </section>
  </div>
</template>

<script setup>
const features = [
  { title: '机票管理', desc: '航班查询、订票、退改签全流程管理', icon: 'Promotion', color: '#409eff' },
  { title: '签证服务', desc: '签证材料管理、进度跟踪、文档归档', icon: 'Document', color: '#67c23a' },
  { title: '旅游产品', desc: '线路设计、报价管理、团队操作', icon: 'Location', color: '#e6a23c' },
  { title: '财务管理', desc: '发票、收据、对账、报表一体化', icon: 'Money', color: '#f56c6c' },
  { title: '客户管理', desc: '客户档案、常用旅客、沟通记录', icon: 'User', color: '#909399' },
  { title: 'AI 智能', desc: '智能客服、自动报价、对账分类', icon: 'MagicStick', color: '#a855f7' },
]
</script>

<style scoped>
.home-page { min-height: 100vh; }
.hero {
  background: linear-gradient(135deg, #1890ff 0%, #722ed1 100%);
  color: white;
  padding: 100px 0 80px;
  text-align: center;
}
.hero h1 { font-size: 48px; margin-bottom: 16px; }
.subtitle { font-size: 20px; opacity: 0.9; margin-bottom: 32px; }
.container { max-width: 1200px; margin: 0 auto; padding: 0 24px; }
.features { padding: 60px 0; text-align: center; }
.features h2 { font-size: 32px; margin-bottom: 40px; }
.feature-card { text-align: center; padding: 30px 20px; margin-bottom: 24px; }
.feature-card h3 { margin: 16px 0 8px; }
.feature-card p { color: #666; font-size: 14px; }
</style>
