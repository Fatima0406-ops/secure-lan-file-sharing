<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../api'
import { loadUser } from '../auth'

const email = ref('')
const password = ref('')
const message = ref('')
const router = useRouter()

async function submit() {
  const r = await api('/auth/login', { method: 'POST', body: { email: email.value, password: password.value } })
  if (r.ok) {
    await loadUser()
    router.push('/files')
  } else {
    message.value = r.error ? r.error.message : 'Login failed'
  }
}
</script>

<template>
  <h2>Login</h2>
  <input v-model='email' placeholder='Email'>
  <input v-model='password' type='password' placeholder='Password'>
  <button @click='submit'>Log in</button>
  <p>{{ message }}</p>
</template>
