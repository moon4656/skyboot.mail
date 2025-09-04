import axios from 'axios'
import { useAuthStore } from '@/stores/auth'
import router from '@/router'

/**
 * Axios 기본 설정
 */
axios.defaults.baseURL = 'http://localhost:8000'
axios.defaults.timeout = 10000

/**
 * 요청 인터셉터 - 모든 요청에 토큰 자동 추가
 */
axios.interceptors.request.use(
  (config) => {
    const authStore = useAuthStore()
    
    // 액세스 토큰이 있으면 헤더에 추가
    if (authStore.accessToken) {
      config.headers.Authorization = `Bearer ${authStore.accessToken}`
    }
    
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

/**
 * 응답 인터셉터 - 토큰 만료 시 자동 갱신
 */
axios.interceptors.response.use(
  (response) => {
    return response
  },
  async (error) => {
    const authStore = useAuthStore()
    const originalRequest = error.config
    
    // 401 에러이고 아직 재시도하지 않은 요청인 경우
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true
      
      try {
        // 토큰 갱신 시도
        await authStore.refreshAccessToken()
        
        // 원래 요청에 새로운 토큰 적용
        originalRequest.headers.Authorization = `Bearer ${authStore.accessToken}`
        
        // 원래 요청 재시도
        return axios(originalRequest)
      } catch (refreshError) {
        // 토큰 갱신 실패 시 로그인 페이지로 리다이렉트
        authStore.logout()
        router.push('/login')
        return Promise.reject(refreshError)
      }
    }
    
    return Promise.reject(error)
  }
)

export default axios