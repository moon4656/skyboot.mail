<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

// 폼 데이터
const formData = reactive({
  email: '',
  password: ''
})

// 폼 검증 규칙
const rules = {
  email: [
    { required: true, message: '이메일을 입력해주세요.' },
    { type: 'email', message: '올바른 이메일 형식을 입력해주세요.' }
  ],
  password: [
    { required: true, message: '비밀번호를 입력해주세요.' },
    { min: 6, message: '비밀번호는 최소 6자 이상이어야 합니다.' }
  ]
}

// 로딩 상태
const isLoading = ref(false)

/**
 * 로그인 처리
 */
const handleLogin = async () => {
  isLoading.value = true
  authStore.clearError()
  
  try {
    await authStore.login({
      email: formData.email,
      password: formData.password
    })
    
    // 로그인 성공 시 대시보드로 이동
    router.push('/dashboard')
  } catch (error) {
    console.error('로그인 실패:', error)
  } finally {
    isLoading.value = false
  }
}
</script>

<template>
  <div class="login-container">
    <va-row justify="center">
      <va-col :xs="12" :sm="8" :md="6" :lg="4">
        <va-card>
          <va-card-content>
            <!-- 헤더 -->
            <div class="text-center mb-4">
              <va-icon name="mail" size="3rem" color="primary" class="mb-3" />
              <h2>로그인</h2>
              <p class="text-secondary">
                SkyBoot Mail에 오신 것을 환영합니다
              </p>
            </div>
            
            <!-- 에러 메시지 -->
            <va-alert
              v-if="authStore.error"
              color="danger"
              class="mb-4"
              closeable
              @close="authStore.clearError"
            >
              {{ authStore.error }}
            </va-alert>
            
            <!-- 로그인 폼 -->
            <form @submit.prevent="handleLogin">
              <div class="mb-4">
                <va-input
                  v-model="formData.email"
                  type="email"
                  label="이메일"
                  placeholder="이메일을 입력하세요"
                  :rules="rules.email"
                  required
                >
                  <template #prepend>
                    <va-icon name="email" />
                  </template>
                </va-input>
              </div>
              
              <div class="mb-4">
                <va-input
                  v-model="formData.password"
                  type="password"
                  label="비밀번호"
                  placeholder="비밀번호를 입력하세요"
                  :rules="rules.password"
                  required
                >
                  <template #prepend>
                    <va-icon name="lock" />
                  </template>
                </va-input>
              </div>
              
              <!-- 로그인 버튼 -->
              <va-button
                type="submit"
                :loading="isLoading"
                :disabled="!formData.email || !formData.password"
                class="w-full mb-3"
                size="large"
              >
                로그인
              </va-button>
            </form>
            
            <!-- 회원가입 링크 -->
            <div class="text-center">
              <p class="text-secondary">
                계정이 없으신가요?
                <router-link to="/register" class="link">
                  회원가입
                </router-link>
              </p>
            </div>
          </va-card-content>
        </va-card>
      </va-col>
    </va-row>
  </div>
</template>

<style scoped>
.login-container {
  min-height: calc(100vh - 64px);
  display: flex;
  align-items: center;
  padding: 2rem;
}

.w-full {
  width: 100%;
}

.link {
  color: var(--va-primary);
  text-decoration: none;
  font-weight: 500;
}

.link:hover {
  text-decoration: underline;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .login-container {
    padding: 1rem;
  }
}
</style>