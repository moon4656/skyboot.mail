<script setup>
import { ref, reactive, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'
import axios from '@/utils/axios'

const authStore = useAuthStore()

// 폼 데이터
const formData = reactive({
  to: '',
  cc: '',
  bcc: '',
  subject: '',
  body: '',
  isHtml: false
})

// 상태 관리
const isLoading = ref(false)
const isSent = ref(false)
const error = ref(null)
const sendResult = ref(null)

// 폼 검증 규칙
const rules = {
  to: [
    { required: true, message: '수신자 이메일을 입력해주세요.' },
    { 
      validator: (value) => {
        const emails = value.split(',').map(email => email.trim())
        return emails.every(email => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))
      },
      message: '올바른 이메일 형식을 입력해주세요. (여러 개인 경우 쉼표로 구분)'
    }
  ],
  subject: [
    { required: true, message: '제목을 입력해주세요.' },
    { min: 1, max: 200, message: '제목은 1-200자 사이여야 합니다.' }
  ],
  body: [
    { required: true, message: '내용을 입력해주세요.' },
    { min: 1, message: '내용을 입력해주세요.' }
  ]
}

// 폼 유효성 검사
const isFormValid = computed(() => {
  return formData.to && 
         formData.subject && 
         formData.body &&
         /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.to.split(',')[0].trim())
})

// 글자 수 계산
const subjectLength = computed(() => formData.subject.length)
const bodyLength = computed(() => formData.body.length)

/**
 * 이메일 발송 처리
 */
const handleSendEmail = async () => {
  if (!isFormValid.value) return
  
  isLoading.value = true
  error.value = null
  isSent.value = false
  
  try {
    const emailData = {
      to: formData.to.split(',').map(email => email.trim()),
      cc: formData.cc ? formData.cc.split(',').map(email => email.trim()) : [],
      bcc: formData.bcc ? formData.bcc.split(',').map(email => email.trim()) : [],
      subject: formData.subject,
      body: formData.body,
      is_html: formData.isHtml
    }
    
    const response = await axios.post('/mail/send', emailData)
    
    sendResult.value = response.data
    isSent.value = true
    
    // 폼 초기화
    Object.assign(formData, {
      to: '',
      cc: '',
      bcc: '',
      subject: '',
      body: '',
      isHtml: false
    })
    
  } catch (err) {
    error.value = err.response?.data?.detail || '이메일 발송에 실패했습니다.'
    console.error('이메일 발송 실패:', err)
  } finally {
    isLoading.value = false
  }
}

/**
 * 폼 초기화
 */
const resetForm = () => {
  Object.assign(formData, {
    to: '',
    cc: '',
    bcc: '',
    subject: '',
    body: '',
    isHtml: false
  })
  error.value = null
  isSent.value = false
  sendResult.value = null
}

/**
 * 템플릿 적용
 */
const applyTemplate = (template) => {
  switch (template) {
    case 'welcome':
      formData.subject = '환영합니다!'
      formData.body = `안녕하세요!

SkyBoot Mail 서비스에 오신 것을 환영합니다.
저희 서비스를 통해 편리하게 이메일을 발송하실 수 있습니다.

감사합니다.
SkyBoot Mail 팀`
      break
    case 'notification':
      formData.subject = '알림: 중요한 업데이트'
      formData.body = `안녕하세요,

중요한 업데이트가 있어 알려드립니다.

자세한 내용은 첨부된 문서를 확인해주세요.

감사합니다.`
      break
    case 'reminder':
      formData.subject = '리마인더: 일정 확인'
      formData.body = `안녕하세요,

예정된 일정에 대해 리마인더를 보내드립니다.

일시: [날짜와 시간을 입력하세요]
장소: [장소를 입력하세요]

참석 확인 부탁드립니다.

감사합니다.`
      break
  }
}
</script>

<template>
  <div class="mail-send-container">
    <!-- 헤더 -->
    <div class="mail-header mb-6">
      <h1 class="display-5 mb-2">이메일 발송</h1>
      <p class="text-secondary">
        받는 사람에게 이메일을 발송해보세요
      </p>
    </div>
    
    <!-- 성공 메시지 -->
    <va-alert
      v-if="isSent"
      color="success"
      class="mb-4"
      closeable
      @close="isSent = false"
    >
      <va-icon name="check_circle" class="mr-2" />
      이메일이 성공적으로 발송되었습니다!
      <div v-if="sendResult" class="mt-2 text-sm">
        발송 ID: {{ sendResult.message_id }}
      </div>
    </va-alert>
    
    <!-- 에러 메시지 -->
    <va-alert
      v-if="error"
      color="danger"
      class="mb-4"
      closeable
      @close="error = null"
    >
      <va-icon name="error" class="mr-2" />
      {{ error }}
    </va-alert>
    
    <va-row>
      <!-- 메일 작성 폼 -->
      <va-col :xs="12" :lg="8">
        <va-card>
          <va-card-content>
            <form @submit.prevent="handleSendEmail">
              <!-- 수신자 -->
              <div class="mb-4">
                <va-input
                  v-model="formData.to"
                  label="받는 사람 *"
                  placeholder="example@email.com (여러 개인 경우 쉼표로 구분)"
                  :rules="rules.to"
                  required
                >
                  <template #prepend>
                    <va-icon name="person" />
                  </template>
                </va-input>
              </div>
              
              <!-- 참조 -->
              <div class="mb-4">
                <va-input
                  v-model="formData.cc"
                  label="참조 (CC)"
                  placeholder="참조할 이메일 주소 (선택사항)"
                >
                  <template #prepend>
                    <va-icon name="cc" />
                  </template>
                </va-input>
              </div>
              
              <!-- 숨은 참조 -->
              <div class="mb-4">
                <va-input
                  v-model="formData.bcc"
                  label="숨은 참조 (BCC)"
                  placeholder="숨은 참조할 이메일 주소 (선택사항)"
                >
                  <template #prepend>
                    <va-icon name="visibility_off" />
                  </template>
                </va-input>
              </div>
              
              <!-- 제목 -->
              <div class="mb-4">
                <va-input
                  v-model="formData.subject"
                  label="제목 *"
                  placeholder="이메일 제목을 입력하세요"
                  :rules="rules.subject"
                  required
                >
                  <template #prepend>
                    <va-icon name="subject" />
                  </template>
                  <template #append>
                    <span class="text-sm text-secondary">{{ subjectLength }}/200</span>
                  </template>
                </va-input>
              </div>
              
              <!-- HTML 형식 옵션 -->
              <div class="mb-4">
                <va-checkbox
                  v-model="formData.isHtml"
                  label="HTML 형식으로 발송"
                />
              </div>
              
              <!-- 내용 -->
              <div class="mb-4">
                <va-textarea
                  v-model="formData.body"
                  label="내용 *"
                  placeholder="이메일 내용을 입력하세요"
                  :rules="rules.body"
                  :min-rows="8"
                  :max-rows="20"
                  autosize
                  required
                >
                  <template #append>
                    <span class="text-sm text-secondary">{{ bodyLength }}자</span>
                  </template>
                </va-textarea>
              </div>
              
              <!-- 액션 버튼 -->
              <div class="action-buttons">
                <va-button
                  type="submit"
                  :loading="isLoading"
                  :disabled="!isFormValid"
                  size="large"
                  class="mr-3"
                >
                  <va-icon name="send" class="mr-2" />
                  이메일 발송
                </va-button>
                
                <va-button
                  type="button"
                  preset="secondary"
                  size="large"
                  @click="resetForm"
                >
                  <va-icon name="refresh" class="mr-2" />
                  초기화
                </va-button>
              </div>
            </form>
          </va-card-content>
        </va-card>
      </va-col>
      
      <!-- 사이드바 -->
      <va-col :xs="12" :lg="4">
        <!-- 템플릿 -->
        <va-card class="mb-4">
          <va-card-content>
            <h4 class="mb-3">이메일 템플릿</h4>
            <p class="text-secondary text-sm mb-3">
              자주 사용하는 템플릿을 선택하여 빠르게 작성하세요
            </p>
            
            <div class="template-buttons">
              <va-button
                preset="secondary"
                size="small"
                class="mb-2 w-full"
                @click="applyTemplate('welcome')"
              >
                환영 메시지
              </va-button>
              
              <va-button
                preset="secondary"
                size="small"
                class="mb-2 w-full"
                @click="applyTemplate('notification')"
              >
                알림 메시지
              </va-button>
              
              <va-button
                preset="secondary"
                size="small"
                class="w-full"
                @click="applyTemplate('reminder')"
              >
                리마인더
              </va-button>
            </div>
          </va-card-content>
        </va-card>
        
        <!-- 발송 팁 -->
        <va-card>
          <va-card-content>
            <h4 class="mb-3">발송 팁</h4>
            <ul class="tips-list">
              <li>제목은 간결하고 명확하게 작성하세요</li>
              <li>여러 수신자는 쉼표(,)로 구분하세요</li>
              <li>HTML 형식을 사용하면 서식이 적용됩니다</li>
              <li>중요한 내용은 BCC보다 CC를 사용하세요</li>
              <li>발송 전 내용을 다시 한 번 확인하세요</li>
            </ul>
          </va-card-content>
        </va-card>
      </va-col>
    </va-row>
  </div>
</template>

<style scoped>
.mail-send-container {
  max-width: 1200px;
  margin: 0 auto;
}

.mail-header {
  text-align: center;
}

.display-5 {
  font-size: 2.5rem;
  font-weight: 300;
}

.action-buttons {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.template-buttons {
  display: flex;
  flex-direction: column;
}

.w-full {
  width: 100%;
}

.tips-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.tips-list li {
  padding: 0.5rem 0;
  border-bottom: 1px solid var(--va-background-border);
  font-size: 0.875rem;
  color: var(--va-secondary);
}

.tips-list li:last-child {
  border-bottom: none;
}

.tips-list li:before {
  content: '💡';
  margin-right: 0.5rem;
}

.text-sm {
  font-size: 0.875rem;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .action-buttons {
    flex-direction: column;
  }
  
  .action-buttons .va-button {
    width: 100%;
    margin: 0 0 0.5rem 0;
  }
}
</style>