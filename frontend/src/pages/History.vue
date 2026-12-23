<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../api'

const rows = ref([])
const message = ref('')

onMounted(async () => {
  const r = await api('/files/history')
  if (r.ok) rows.value = r.data
  else message.value = r.error ? r.error.message : 'Could not load'
})
</script>

<template>
  <h2>History</h2>
  <p>{{ message }}</p>
  <table v-if="rows.length">
    <tr><th v-for="(value, key) in rows[0]" :key="key">{{ key }}</th></tr>
    <tr v-for="(row, i) in rows" :key="i">
      <td v-for="(value, key) in row" :key="key">{{ value }}</td>
    </tr>
  </table>
</template>
