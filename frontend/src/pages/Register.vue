<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../api'

const email = ref('')
const password = ref('')
const phone = ref('')
const message = ref('')
const details = ref(null)
const router = useRouter()

async function submit() {
  const r = await api('/auth/register', { method: 'POST', body: { email: email.value, password: password.value, phone: phone.value } })
  if (r.status === 201) return router.push('/login')
  message.value = r.error ? r.error.message : 'Registration failed'
  details.value = r.error && r.error.details
}
</script>

<template>
  <h2>Register</h2>
  <input v-model="email" placeholder="Email">
  <input v-model="password" type="password" placeholder="Password">
  <input v-model="phone" placeholder="Phone">
  <button @click="submit">Register</button>
  <p>{{ message }}</p>
  <pre v-if="details">{{ details }}</pre>
</template>
