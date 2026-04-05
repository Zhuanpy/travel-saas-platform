<template>
  <div class="tenant-home">
    <div class="welcome-section">
      <h1>Welcome to {{ tenant?.name }}</h1>
      <p v-if="tenant?.description">{{ tenant.description }}</p>
      <p v-else>Professional travel services provider</p>
    </div>

    <el-row :gutter="24" class="info-cards">
      <el-col :span="8">
        <el-card shadow="hover">
          <el-icon :size="32" color="#409eff"><Promotion /></el-icon>
          <h3>Our Services</h3>
          <p>Flights, Visa, Tour packages and more</p>
          <el-button text type="primary" @click="$router.push(`/t/${tenant?.slug}/services`)">
            View Services &rarr;
          </el-button>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover">
          <el-icon :size="32" color="#67c23a"><ChatDotRound /></el-icon>
          <h3>Contact Us</h3>
          <p>Get in touch with our team</p>
          <el-button text type="primary" @click="$router.push(`/t/${tenant?.slug}/contact`)">
            Contact &rarr;
          </el-button>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover">
          <el-icon :size="32" color="#e6a23c"><Star /></el-icon>
          <h3>Why Choose Us</h3>
          <p>Years of experience in travel industry</p>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
defineProps({ tenant: Object })
</script>

<style scoped>
.welcome-section { text-align: center; padding: 40px 0; }
.welcome-section h1 { font-size: 36px; margin-bottom: 12px; }
.welcome-section p { font-size: 18px; color: #666; }
.info-cards { margin-top: 40px; }
.info-cards .el-card { text-align: center; padding: 20px; }
.info-cards h3 { margin: 12px 0 8px; }
.info-cards p { color: #999; font-size: 14px; margin-bottom: 12px; }
</style>
