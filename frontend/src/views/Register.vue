<script setup>
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

// 폼 데이터
const formData = reactive({
  email: '',
  password: '',
  confirmPassword: ''
})

// 폼 검증 규칙
const rules = {
  email: [
    { required: true, message: '이메일을 입력해주세요.' },
    { type: 'email', message: '올바른 이메일 형식을 입력해주세요.' }
  ],
  password: [
    { required: true, message: '비밀번호를 입력해주세요.' },
    { min: 6, message: '비밀번호는 최소 6자 이상이어야 합니다.' },
    { 
      validator: (value) => {
        const hasLetter = /[a-zA-Z]/.test(value)
        const hasNumber = /\d/.test(value)
        return hasLetter && hasNumber
      },
      message: '비밀번호는 영문과 숫자를 포함해야 합니다.'
    }
  ],
  confirmPassword: [
    { required: true, message: '비밀번호 확인을 입력해주세요.' },
    {
      validator: (value) => value === formData.password,
      message: '비밀번호가 일치하지 않습니다.'
    }
  ]
}

// 로딩 상태
const isLoading = ref(false)

// 비밀번호 강도 계산
const passwordStrength = computed(() => {
  const password = formData.password
  if (!password) return { level: 0, text: '', color: 'secondary' }
  
  let score = 0
  let feedback = []
  
  // 길이 체크
  if (password.length >= 6) score += 1
  else feedback.push('6자 이상')
  
  // 영문 체크
  if (/[a-zA-Z]/.test(password)) score += 1
  else feedback.push('영문 포함')
  
  // 숫자 체크
  if (/\d/.test(password)) score += 1
  else feedback.push('숫자 포함')
  
  // 특수문자 체크
  if (/[!@#$%^&*(),.?":{}|<>]/.test(password)) score += 1
  else feedback.push('특수문자 포함')
  
  const levels = [
    { level: 0, text: '매우 약함', color: 'danger' },
    { level: 1, text: '약함', color: 'warning' },
    { level: 2, text: '보통', color: 'info' },
    { level: 3, text: '강함', color: 'success' },
    { level: 4, text: '매우 강함', color: 'success' }
  ]
  
  return {
    ...levels[score],
    feedback: feedback.join(', ')
  }
})

// 폼 유효성 검사
const isFormValid = computed(() => {
  return formData.email && 
         formData.password && 
         formData.confirmPassword &&
         formData.password === formData.confirmPassword &&
         formData.password.length >= 6
})

/**
 * 회원가입 처리
 */
const handleRegister = async () => {
  if (!isFormValid.value) return
  
  isLoading.value = true
  authStore.clearError()
  
  try {
    await authStore.register({
      email: formData.email,
      password: formData.password
    })
    
    // 회원가입 성공 시 대시보드로 이동
    router.push('/dashboard')
  } catch (error) {
    console.error('회원가입 실패:', error)
  } finally {
    isLoading.value = false
  }
}
</script>

<template>
  <div class="register-container">
    <va-row justify="center">
      <va-col :xs="12" :sm="8" :md="6" :lg="4">
        <va-card>
          <va-card-content>
            <!-- 헤더 -->
            <div class="text-center mb-4">
              <va-icon name="person_add" size="3rem" color="primary" class="mb-3" />
              <h2>회원가입</h2>
              <p class="text-secondary">
                SkyBoot Mail 계정을 만들어보세요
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
            
            <!-- 회원가입 폼 -->
            <form @submit.prevent="handleRegister">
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
                
                <!-- 비밀번호 강도 표시 -->
                <div v-if="formData.password" class="password-strength mt-2">
                  <div class="strength-bar">
                    <div 
                      class="strength-fill"
                      :class="`strength-${passwordStrength.level}`"
                      :style="{ width: `${(passwordStrength.level / 4) * 100}%` }"
                    ></div>
                  </div>
                  <div class="strength-text">
                    <span :class="`text-${passwordStrength.color}`">
                      {{ passwordStrength.text }}
                    </span>
                    <span v-if="passwordStrength.feedback" class="text-secondary text-sm">
                      ({{ passwordStrength.feedback }})
                    </span>
                  </div>
                </div>
              </div>
              
              <div class="mb-4">
                <va-input
                  v-model="formData.confirmPassword"
                  type="password"
                  label="비밀번호 확인"
                  placeholder="비밀번호를 다시 입력하세요"
                  :rules="rules.confirmPassword"
                  required
                >
                  <template #prepend>
                    <va-icon name="lock" />
                  </template>
                </va-input>
              </div>
              
              <!-- 이용약관 동의 -->
              <div class="mb-4">
                <va-checkbox
                  v-model="agreedToTerms"
                  label="이용약관 및 개인정보처리방침에 동의합니다"
                  required
                />
              </div>
              
              <!-- 회원가입 버튼 -->
              <va-button
                type="submit"
                :loading="isLoading"
                :disabled="!isFormValid"
                class="w-full mb-3"
                size="large"
              >
                회원가입
              </va-button>
            </form>
            
            <!-- 로그인 링크 -->
            <div class="text-center">
              <p class="text-secondary">
                이미 계정이 있으신가요?
                <router-link to="/login" class="link">
                  로그인
                </router-link>
              </p>
            </div>
          </va-card-content>
        </va-card>
      </va-col>
    </va-row>
  </div>
</template>

<script>
export default {
  data() {
    return {
      agreedToTerms: false
    }
  }
}
</script>

<style scoped>
.register-container {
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

.password-strength {
  margin-top: 0.5rem;
}

.strength-bar {
  height: 4px;
  background-color: #e0e0e0;
  border-radius: 2px;
  overflow: hidden;
}

.strength-fill {
  height: 100%;
  transition: width 0.3s ease, background-color 0.3s ease;
}

.strength-0 { background-color: #f44336; }
.strength-1 { background-color: #ff9800; }
.strength-2 { background-color: #2196f3; }
.strength-3 { background-color: #4caf50; }
.strength-4 { background-color: #4caf50; }

.strength-text {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 0.25rem;
  font-size: 0.875rem;
}

.text-sm {
  font-size: 0.75rem;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .register-container {
    padding: 1rem;
  }
}
</style>