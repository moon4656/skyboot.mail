import { defineStore } from 'pinia'
import axios from 'axios'

/**
 * 인증 관련 상태 관리 스토어
 */
export const useAuthStore = defineStore('auth', {
  state: () => ({
    // 사용자 정보
    user: null,
    // 액세스 토큰
    accessToken: localStorage.getItem('accessToken') || null,
    // 리프레시 토큰
    refreshToken: localStorage.getItem('refreshToken') || null,
    // 로딩 상태
    loading: false,
    // 에러 메시지
    error: null
  }),

  getters: {
    /**
     * 사용자가 로그인되어 있는지 확인
     */
    isAuthenticated: (state) => !!state.accessToken,
    
    /**
     * 현재 사용자 정보 반환
     */
    currentUser: (state) => state.user
  },

  actions: {
    /**
     * 사용자 회원가입
     * @param {Object} userData - 회원가입 데이터 (email, password)
     */
    async register(userData) {
      this.loading = true
      this.error = null
      
      try {
        const response = await axios.post('/auth/register', userData)
        
        // 회원가입 성공 시 자동 로그인
        await this.login({
          email: userData.email,
          password: userData.password
        })
        
        return response.data
      } catch (error) {
        this.error = error.response?.data?.detail || '회원가입에 실패했습니다.'
        throw error
      } finally {
        this.loading = false
      }
    },

    /**
     * 사용자 로그인
     * @param {Object} credentials - 로그인 정보 (email, password)
     */
    async login(credentials) {
      this.loading = true
      this.error = null
      
      try {
        // FormData 형식으로 전송 (OAuth2PasswordRequestForm)
        const formData = new FormData()
        formData.append('username', credentials.email)
        formData.append('password', credentials.password)
        
        const response = await axios.post('/auth/login', formData, {
          headers: {
            'Content-Type': 'application/x-www-form-urlencoded'
          }
        })
        
        const { access_token, refresh_token, user } = response.data
        
        // 토큰과 사용자 정보 저장
        this.accessToken = access_token
        this.refreshToken = refresh_token
        this.user = user
        
        // 로컬 스토리지에 토큰 저장
        localStorage.setItem('accessToken', access_token)
        localStorage.setItem('refreshToken', refresh_token)
        
        // Axios 기본 헤더에 토큰 설정
        axios.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
        
        return response.data
      } catch (error) {
        this.error = error.response?.data?.detail || '로그인에 실패했습니다.'
        throw error
      } finally {
        this.loading = false
      }
    },

    /**
     * 토큰 갱신
     */
    async refreshAccessToken() {
      if (!this.refreshToken) {
        throw new Error('리프레시 토큰이 없습니다.')
      }
      
      try {
        const response = await axios.post('/auth/refresh', {
          refresh_token: this.refreshToken
        })
        
        const { access_token, refresh_token } = response.data
        
        // 새로운 토큰으로 업데이트
        this.accessToken = access_token
        this.refreshToken = refresh_token
        
        // 로컬 스토리지 업데이트
        localStorage.setItem('accessToken', access_token)
        localStorage.setItem('refreshToken', refresh_token)
        
        // Axios 기본 헤더 업데이트
        axios.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
        
        return access_token
      } catch (error) {
        // 리프레시 토큰도 만료된 경우 로그아웃
        this.logout()
        throw error
      }
    },

    /**
     * 사용자 로그아웃
     */
    logout() {
      // 상태 초기화
      this.user = null
      this.accessToken = null
      this.refreshToken = null
      this.error = null
      
      // 로컬 스토리지에서 토큰 제거
      localStorage.removeItem('accessToken')
      localStorage.removeItem('refreshToken')
      
      // Axios 기본 헤더에서 토큰 제거
      delete axios.defaults.headers.common['Authorization']
    },

    /**
     * 앱 초기화 시 토큰 복원
     */
    initializeAuth() {
      const token = localStorage.getItem('accessToken')
      if (token) {
        this.accessToken = token
        axios.defaults.headers.common['Authorization'] = `Bearer ${token}`
      }
    },

    /**
     * 에러 메시지 초기화
     */
    clearError() {
      this.error = null
    }
  }
})