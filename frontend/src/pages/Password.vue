<script setup>
import { ref } from 'vue'
import { api } from '../api'

const oldPassword = ref('')
const newPassword = ref('')
const message = ref('')

async function submit() {
  const r = await api('/auth/password', { method: 'PUT', body: { old_password: oldPassword.value, new_password: newPassword.value } })
  if (r.ok) {
    message.value = 'Password changed'
    oldPassword.value = newPassword.value = ''
  } else {
    message.value = r.error ? r.error.message : 'Could not change password'
  }
}
</script>

<template>
  <h2>Change password</h2>
  <input v-model="oldPassword" type="password" placeholder="Old password">
  <input v-model="newPassword" type="password" placeholder="New password">
  <button @click="submit">Change</button>
  <p>{{ message }}</p>
</template>
