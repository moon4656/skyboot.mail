<script setup>
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
</script>

<template>
  <div class="home-container">
    <!-- 히어로 섹션 -->
    <va-card class="hero-section">
      <va-card-content>
        <div class="text-center">
          <va-icon name="mail" size="4rem" color="primary" class="mb-4" />
          <h1 class="display-4 mb-4">SkyBoot Mail</h1>
          <p class="lead mb-4">
            간편하고 안전한 이메일 발송 서비스입니다.<br>
            회원가입 후 바로 이메일을 발송해보세요.
          </p>
          
          <div class="action-buttons" v-if="!authStore.isAuthenticated">
            <router-link to="/register">
              <va-button size="large" class="mr-3">
                무료로 시작하기
              </va-button>
            </router-link>
            <router-link to="/login">
              <va-button size="large" preset="secondary">
                로그인
              </va-button>
            </router-link>
          </div>
          
          <div class="action-buttons" v-else>
            <router-link to="/mail">
              <va-button size="large" class="mr-3">
                메일 발송하기
              </va-button>
            </router-link>
            <router-link to="/dashboard">
              <va-button size="large" preset="secondary">
                대시보드
              </va-button>
            </router-link>
          </div>
        </div>
      </va-card-content>
    </va-card>
    
    <!-- 기능 소개 섹션 -->
    <div class="features-section mt-6">
      <h2 class="text-center mb-4">주요 기능</h2>
      <va-row>
        <va-col :xs="12" :md="4">
          <va-card class="feature-card">
            <va-card-content class="text-center">
              <va-icon name="security" size="3rem" color="success" class="mb-3" />
              <h4 class="mb-3">안전한 인증</h4>
              <p>
                JWT 토큰 기반의 안전한 사용자 인증 시스템으로
                개인정보를 보호합니다.
              </p>
            </va-card-content>
          </va-card>
        </va-col>
        
        <va-col :xs="12" :md="4">
          <va-card class="feature-card">
            <va-card-content class="text-center">
              <va-icon name="send" size="3rem" color="primary" class="mb-3" />
              <h4 class="mb-3">간편한 발송</h4>
              <p>
                직관적인 인터페이스로 누구나 쉽게
                이메일을 작성하고 발송할 수 있습니다.
              </p>
            </va-card-content>
          </va-card>
        </va-col>
        
        <va-col :xs="12" :md="4">
          <va-card class="feature-card">
            <va-card-content class="text-center">
              <va-icon name="speed" size="3rem" color="warning" class="mb-3" />
              <h4 class="mb-3">빠른 전송</h4>
              <p>
                최적화된 메일 서버를 통해
                빠르고 안정적인 이메일 전송을 제공합니다.
              </p>
            </va-card-content>
          </va-card>
        </va-col>
      </va-row>
    </div>
    
    <!-- 시작하기 섹션 -->
    <va-card class="cta-section mt-6" v-if="!authStore.isAuthenticated">
      <va-card-content>
        <div class="text-center">
          <h3 class="mb-3">지금 바로 시작해보세요!</h3>
          <p class="mb-4">
            회원가입은 무료이며, 바로 이메일 발송 기능을 사용할 수 있습니다.
          </p>
          <router-link to="/register">
            <va-button size="large">
              회원가입하기
            </va-button>
          </router-link>
        </div>
      </va-card-content>
    </va-card>
  </div>
</template>

<style scoped>
.home-container {
  max-width: 1200px;
  margin: 0 auto;
}

.hero-section {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 3rem 2rem;
  margin-bottom: 2rem;
}

.hero-section .va-card__content {
  background: transparent;
}

.display-4 {
  font-size: 3rem;
  font-weight: 300;
}

.lead {
  font-size: 1.25rem;
  font-weight: 300;
  line-height: 1.6;
}

.action-buttons {
  margin-top: 2rem;
}

.features-section {
  padding: 2rem 0;
}

.feature-card {
  height: 100%;
  transition: transform 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-5px);
}

.cta-section {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
  color: white;
  padding: 2rem;
}

.cta-section .va-card__content {
  background: transparent;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .hero-section {
    padding: 2rem 1rem;
  }
  
  .display-4 {
    font-size: 2rem;
  }
  
  .action-buttons .va-button {
    display: block;
    width: 100%;
    margin: 0.5rem 0;
  }
}
</style>