<template>
  <div class="contact-page">
    <h2>Contact Us</h2>
    <el-card v-if="contact" class="contact-card">
      <el-descriptions :column="1" border>
        <el-descriptions-item label="Company">{{ contact.company }}</el-descriptions-item>
        <el-descriptions-item label="Email">
          <a :href="`mailto:${contact.email}`">{{ contact.email || '-' }}</a>
        </el-descriptions-item>
        <el-descriptions-item label="Phone">{{ contact.phone || '-' }}</el-descriptions-item>
        <el-descriptions-item label="Address">{{ contact.address || '-' }}</el-descriptions-item>
        <el-descriptions-item label="Country">{{ contact.country || '-' }}</el-descriptions-item>
      </el-descriptions>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../../api'

const route = useRoute()
const contact = ref(null)

onMounted(async () => {
  try {
    const { data } = await api.get(`/t/${route.params.slug}/contact`)
    contact.value = data
  } catch (err) {
    console.error(err)
  }
})
</script>

<style scoped>
.contact-page h2 { margin-bottom: 24px; }
.contact-card { max-width: 600px; }
</style>
