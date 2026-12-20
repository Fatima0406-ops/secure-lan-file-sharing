<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../api'

const email = ref('')
const password = ref('')
const phone = ref('')
const message = ref('')
const router = useRouter()

async function submit() {
  const r = await api('/auth/register', { method: 'POST', body: { email: email.value, password: password.value, phone: phone.value || null } })
  if (r.ok) {
    router.push('/login')
  } else {
    message.value = r.error ? r.error.message : 'Registration failed'
    if (r.error && r.error.details) {
      message.value += ': ' + r.error.details.map(d => d.field + ' ' + d.msg).join(', ')
    }
  }
}
</script>

<template>
  <h2>Register</h2>
  <input v-model='email' placeholder='Email'>
  <input v-model='password' type='password' placeholder='Password (8+ characters)'>
  <input v-model='phone' placeholder='Phone (10-15 digits)'>
  <button @click='submit'>Register</button>
  <p>{{ message }}</p>
</template>
