<script setup>
import { onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import '@/utils/axios' // Axios 인터셉터 설정 로드

const authStore = useAuthStore()

/**
 * 앱 초기화 시 인증 상태 복원
 */
onMounted(() => {
  authStore.initializeAuth()
})
</script>

<template>
  <va-app>
    <!-- 메인 레이아웃 -->
    <va-layout>
      <!-- 상단 네비게이션 바 -->
      <template #top>
        <va-navbar color="primary">
          <template #left>
            <va-navbar-item>
              <router-link to="/" class="navbar-brand">
                <va-icon name="mail" size="large" />
                <span class="ml-2 text-white font-weight-bold">SkyBoot Mail</span>
              </router-link>
            </va-navbar-item>
          </template>
          
          <template #right>
            <va-navbar-item v-if="!authStore.isAuthenticated">
              <router-link to="/login">
                <va-button preset="plain" color="white">로그인</va-button>
              </router-link>
            </va-navbar-item>
            <va-navbar-item v-if="!authStore.isAuthenticated">
              <router-link to="/register">
                <va-button color="white" outline>회원가입</va-button>
              </router-link>
            </va-navbar-item>
            
            <va-navbar-item v-if="authStore.isAuthenticated">
              <router-link to="/dashboard">
                <va-button preset="plain" color="white">대시보드</va-button>
              </router-link>
            </va-navbar-item>
            <va-navbar-item v-if="authStore.isAuthenticated">
              <router-link to="/mail">
                <va-button preset="plain" color="white">메일 발송</va-button>
              </router-link>
            </va-navbar-item>
            <va-navbar-item v-if="authStore.isAuthenticated">
              <va-button preset="plain" color="white" @click="authStore.logout">
                로그아웃
              </va-button>
            </va-navbar-item>
          </template>
        </va-navbar>
      </template>
      
      <!-- 메인 콘텐츠 영역 -->
      <template #content>
        <main class="main-content">
          <router-view />
        </main>
      </template>
    </va-layout>
  </va-app>
</template>

<style>
/* 전역 스타일 */
.navbar-brand {
  display: flex;
  align-items: center;
  text-decoration: none;
  color: white;
}

.main-content {
  min-height: calc(100vh - 64px);
  padding: 2rem;
  background-color: #f5f5f5;
}

/* 라우터 링크 스타일 */
a {
  text-decoration: none;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .main-content {
    padding: 1rem;
  }
}
</style>
