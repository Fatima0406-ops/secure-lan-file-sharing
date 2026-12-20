import { createRouter, createWebHistory } from 'vue-router'
import { auth, loadUser } from './auth'
import Login from './pages/Login.vue'
import Register from './pages/Register.vue'
import Files from './pages/Files.vue'
import Upload from './pages/Upload.vue'
import Password from './pages/Password.vue'
import History from './pages/History.vue'
import Admin from './pages/Admin.vue'

const routes = [
  { path: '/', redirect: '/files' },
  { path: '/login', component: Login },
  { path: '/register', component: Register },
  { path: '/files', component: Files, meta: { auth: true } },
  { path: '/upload', component: Upload, meta: { auth: true } },
  { path: '/password', component: Password, meta: { auth: true } },
  { path: '/history', component: History, meta: { auth: true } },
  { path: '/admin', component: Admin, meta: { auth: true, admin: true } }
]

const router = createRouter({ history: createWebHistory(), routes })

router.beforeEach(async (to) => {
  if (!auth.loaded) await loadUser()
  if (to.meta.auth && !auth.user) return '/login'
  if (to.meta.admin && (!auth.user || auth.user.role !== 'admin')) return '/files'
})

export default router
