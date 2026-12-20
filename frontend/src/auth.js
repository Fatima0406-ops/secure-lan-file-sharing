import { reactive } from 'vue'
import { api } from './api'

export const auth = reactive({ user: null, loaded: false })

export async function loadUser() {
  const r = await api('/auth/me')
  auth.user = r.ok ? r.data : null
  auth.loaded = true
}
