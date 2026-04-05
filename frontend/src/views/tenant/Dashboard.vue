<template>
  <div class="dashboard">
    <h2>Dashboard</h2>
    <el-row :gutter="20">
      <el-col :span="6" v-for="stat in stats" :key="stat.label">
        <el-card shadow="hover" class="stat-card">
          <el-statistic :title="stat.label" :value="stat.value">
            <template #prefix>
              <el-icon :color="stat.color"><component :is="stat.icon" /></el-icon>
            </template>
          </el-statistic>
        </el-card>
      </el-col>
    </el-row>

    <el-card class="recent-section" shadow="never">
      <template #header>
        <span>Recent Projects</span>
      </template>
      <el-empty description="No projects yet. Start by creating your first project." />
    </el-card>
  </div>
</template>

<script setup>
const stats = [
  { label: 'Total Projects', value: 0, icon: 'Folder', color: '#409eff' },
  { label: 'Active Bookings', value: 0, icon: 'Tickets', color: '#67c23a' },
  { label: 'Pending Invoices', value: 0, icon: 'Document', color: '#e6a23c' },
  { label: 'This Month Revenue', value: 0, icon: 'Money', color: '#f56c6c' },
]
</script>

<style scoped>
.dashboard h2 { margin-bottom: 24px; }
.stat-card { margin-bottom: 20px; }
.recent-section { margin-top: 12px; }
</style>
