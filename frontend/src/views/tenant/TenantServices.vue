<template>
  <div class="services-page">
    <h2>Our Services</h2>
    <el-row :gutter="20">
      <el-col :span="6" v-for="service in services" :key="service.code">
        <el-card shadow="hover" class="service-card">
          <el-icon :size="36" color="var(--theme-color)">
            <component :is="iconMap[service.code] || 'Suitcase'" />
          </el-icon>
          <h3>{{ service.name }}</h3>
          <p v-if="service.name_cn">{{ service.name_cn }}</p>
        </el-card>
      </el-col>
    </el-row>
    <el-empty v-if="services.length === 0" description="No services available" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../../api'

const route = useRoute()
const services = ref([])

const iconMap = {
  flight: 'Promotion',
  visa: 'Document',
  tour: 'Location',
  hotel: 'House',
  insurance: 'FirstAidKit',
}

onMounted(async () => {
  try {
    const { data } = await api.get(`/t/${route.params.slug}/services`)
    services.value = data.services
  } catch (err) {
    console.error(err)
  }
})
</script>

<style scoped>
.services-page h2 { margin-bottom: 24px; }
.service-card { text-align: center; padding: 24px; margin-bottom: 16px; }
.service-card h3 { margin: 12px 0 4px; }
.service-card p { color: #999; font-size: 13px; }
</style>
