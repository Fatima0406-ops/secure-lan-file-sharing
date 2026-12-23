<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../api'

const files = ref([])
const message = ref('')

function check(r) { message.value = r.ok ? '' : (r.error ? r.error.message : 'Request failed') }

async function load() {
  const r = await api('/files')
  if (r.ok) files.value = r.data
  else check(r)
}
async function remove(id) {
  if (!confirm('Delete this file?')) return
  check(await api('/files/' + id, { method: 'DELETE' }))
  await load()
}
async function rename(f) {
  const name = prompt('New name', f.name)
  if (!name) return
  check(await api('/files/' + f.id, { method: 'PATCH', body: { name } }))
  await load()
}
onMounted(load)
</script>

<template>
  <h2>My files</h2>
  <p>{{ message }}</p>
  <p v-if="!files.length">No files yet.</p>
  <table v-else>
    <tr><th>Name</th><th>Category</th><th>Description</th><th>Size</th><th>Uploaded</th><th></th></tr>
    <tr v-for="f in files" :key="f.id">
      <td>{{ f.name }}</td><td>{{ f.category }}</td><td>{{ f.description }}</td>
      <td>{{ f.size }}</td><td>{{ f.uploaded_at }}</td>
      <td>
        <a :href="`/api/v1/files/${f.id}/download`">Download</a>
        <button @click="rename(f)">Rename</button>
        <button @click="remove(f.id)">Delete</button>
      </td>
    </tr>
  </table>
</template>
