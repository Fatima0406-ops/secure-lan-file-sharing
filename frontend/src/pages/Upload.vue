<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../api'

const title = ref('')
const description = ref('')
const category = ref('General')
const file = ref(null)
const message = ref('')
const router = useRouter()

function pick(e) { file.value = e.target.files[0] }

async function submit() {
  if (!file.value) { message.value = 'Choose a file first'; return }
  const form = new FormData()
  form.append('file', file.value)
  form.append('title', title.value)
  form.append('description', description.value)
  form.append('category', category.value)
  const r = await api('/files', { method: 'POST', body: form })
  if (r.ok) router.push('/files')
  else message.value = r.error ? r.error.message : 'Upload failed'
}
</script>

<template>
  <h2>Upload a file</h2>
  <input type="file" @change="pick">
  <input v-model="title" placeholder="Title (optional)">
  <textarea v-model="description" placeholder="Description"></textarea>
  <select v-model="category">
    <option>General</option><option>Study</option><option>Work</option><option>Personal</option>
  </select>
  <button @click="submit">Upload</button>
  <p>{{ message }}</p>
</template>
