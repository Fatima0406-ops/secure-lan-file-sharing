<script setup>
import { auth } from './auth'
import { api } from './api'
import { useRouter } from 'vue-router'

const router = useRouter()

async function logout() {
  await api('/auth/logout', { method: 'POST' })
  auth.user = null
  router.push('/login')
}
</script>

<template>
  <nav>
    <template v-if='auth.user'>
      <router-link to='/files'>My files</router-link>
      <router-link to='/upload'>Upload</router-link>
      <router-link to='/history'>History</router-link>
      <router-link to='/password'>Password</router-link>
      <router-link v-if="auth.user.role === 'admin'" to='/admin'>Admin</router-link>
      <span>{{ auth.user.email }} ({{ auth.user.role }})</span>
      <button @click='logout'>Logout</button>
    </template>
    <template v-else>
      <router-link to='/login'>Login</router-link>
      <router-link to='/register'>Register</router-link>
    </template>
  </nav>
  <router-view />
</template>
