import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

// 페이지 컴포넌트 임포트
import Home from '@/views/Home.vue'
import Login from '@/views/Login.vue'
import Register from '@/views/Register.vue'
import Dashboard from '@/views/Dashboard.vue'
import MailSend from '@/views/MailSend.vue'

/**
 * Vue Router 라우트 설정
 */
const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home,
    meta: { requiresAuth: false }
  },
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: { requiresAuth: false }
  },
  {
    path: '/register',
    name: 'Register',
    component: Register,
    meta: { requiresAuth: false }
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard,
    meta: { requiresAuth: true }
  },
  {
    path: '/mail',
    name: 'MailSend',
    component: MailSend,
    meta: { requiresAuth: true }
  }
]

/**
 * Vue Router 인스턴스 생성
 */
const router = createRouter({
  history: createWebHistory(),
  routes
})

/**
 * 라우터 가드 설정 - 인증이 필요한 페이지 접근 제어
 */
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  // 인증이 필요한 페이지인지 확인
  if (to.meta.requiresAuth) {
    // 로그인되어 있지 않으면 로그인 페이지로 리다이렉트
    if (!authStore.isAuthenticated) {
      next({ name: 'Login' })
      return
    }
  }
  
  // 이미 로그인된 사용자가 로그인/회원가입 페이지에 접근하려 할 때
  if ((to.name === 'Login' || to.name === 'Register') && authStore.isAuthenticated) {
    next({ name: 'Dashboard' })
    return
  }
  
  next()
})

export default router