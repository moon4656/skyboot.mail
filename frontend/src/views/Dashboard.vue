<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import axios from '@/utils/axios'

const authStore = useAuthStore()

// 대시보드 데이터
const stats = ref({
  totalEmails: 0,
  todayEmails: 0,
  successRate: 0,
  lastEmailSent: null
})

// 최근 이메일 목록
const recentEmails = ref([])

// 로딩 상태
const isLoading = ref(true)

/**
 * 대시보드 데이터 로드
 */
const loadDashboardData = async () => {
  try {
    isLoading.value = true
    
    // 실제 API 호출 시 사용할 코드
    // const response = await axios.get('/dashboard/stats')
    // stats.value = response.data
    
    // 임시 데이터 (백엔드 API 구현 후 제거)
    stats.value = {
      totalEmails: 156,
      todayEmails: 12,
      successRate: 98.5,
      lastEmailSent: new Date().toISOString()
    }
    
    recentEmails.value = [
      {
        id: 1,
        to: 'user@example.com',
        subject: '테스트 이메일',
        status: 'sent',
        sentAt: new Date(Date.now() - 1000 * 60 * 30).toISOString()
      },
      {
        id: 2,
        to: 'admin@company.com',
        subject: '월간 보고서',
        status: 'sent',
        sentAt: new Date(Date.now() - 1000 * 60 * 60 * 2).toISOString()
      },
      {
        id: 3,
        to: 'support@service.com',
        subject: '문의사항',
        status: 'failed',
        sentAt: new Date(Date.now() - 1000 * 60 * 60 * 5).toISOString()
      }
    ]
  } catch (error) {
    console.error('대시보드 데이터 로드 실패:', error)
  } finally {
    isLoading.value = false
  }
}

/**
 * 시간 포맷팅
 */
const formatTime = (dateString) => {
  if (!dateString) return '-'
  
  const date = new Date(dateString)
  const now = new Date()
  const diffMs = now - date
  const diffMins = Math.floor(diffMs / (1000 * 60))
  const diffHours = Math.floor(diffMs / (1000 * 60 * 60))
  const diffDays = Math.floor(diffMs / (1000 * 60 * 60 * 24))
  
  if (diffMins < 1) return '방금 전'
  if (diffMins < 60) return `${diffMins}분 전`
  if (diffHours < 24) return `${diffHours}시간 전`
  if (diffDays < 7) return `${diffDays}일 전`
  
  return date.toLocaleDateString('ko-KR')
}

/**
 * 상태 색상 반환
 */
const getStatusColor = (status) => {
  switch (status) {
    case 'sent': return 'success'
    case 'failed': return 'danger'
    case 'pending': return 'warning'
    default: return 'secondary'
  }
}

/**
 * 상태 텍스트 반환
 */
const getStatusText = (status) => {
  switch (status) {
    case 'sent': return '발송 완료'
    case 'failed': return '발송 실패'
    case 'pending': return '발송 대기'
    default: return '알 수 없음'
  }
}

// 컴포넌트 마운트 시 데이터 로드
onMounted(() => {
  loadDashboardData()
})
</script>

<template>
  <div class="dashboard-container">
    <!-- 헤더 -->
    <div class="dashboard-header mb-6">
      <h1 class="display-5 mb-2">대시보드</h1>
      <p class="text-secondary">
        안녕하세요, {{ authStore.currentUser?.email || '사용자' }}님!
      </p>
    </div>
    
    <!-- 로딩 상태 -->
    <div v-if="isLoading" class="text-center py-8">
      <va-progress-circle indeterminate />
      <p class="mt-3 text-secondary">데이터를 불러오는 중...</p>
    </div>
    
    <!-- 대시보드 콘텐츠 -->
    <div v-else>
      <!-- 통계 카드 -->
      <va-row class="mb-6">
        <va-col :xs="12" :sm="6" :lg="3">
          <va-card class="stat-card">
            <va-card-content>
              <div class="stat-content">
                <div class="stat-icon">
                  <va-icon name="email" size="2rem" color="primary" />
                </div>
                <div class="stat-info">
                  <h3 class="stat-number">{{ stats.totalEmails }}</h3>
                  <p class="stat-label">총 발송 이메일</p>
                </div>
              </div>
            </va-card-content>
          </va-card>
        </va-col>
        
        <va-col :xs="12" :sm="6" :lg="3">
          <va-card class="stat-card">
            <va-card-content>
              <div class="stat-content">
                <div class="stat-icon">
                  <va-icon name="today" size="2rem" color="success" />
                </div>
                <div class="stat-info">
                  <h3 class="stat-number">{{ stats.todayEmails }}</h3>
                  <p class="stat-label">오늘 발송</p>
                </div>
              </div>
            </va-card-content>
          </va-card>
        </va-col>
        
        <va-col :xs="12" :sm="6" :lg="3">
          <va-card class="stat-card">
            <va-card-content>
              <div class="stat-content">
                <div class="stat-icon">
                  <va-icon name="check_circle" size="2rem" color="info" />
                </div>
                <div class="stat-info">
                  <h3 class="stat-number">{{ stats.successRate }}%</h3>
                  <p class="stat-label">성공률</p>
                </div>
              </div>
            </va-card-content>
          </va-card>
        </va-col>
        
        <va-col :xs="12" :sm="6" :lg="3">
          <va-card class="stat-card">
            <va-card-content>
              <div class="stat-content">
                <div class="stat-icon">
                  <va-icon name="schedule" size="2rem" color="warning" />
                </div>
                <div class="stat-info">
                  <h3 class="stat-number">{{ formatTime(stats.lastEmailSent) }}</h3>
                  <p class="stat-label">마지막 발송</p>
                </div>
              </div>
            </va-card-content>
          </va-card>
        </va-col>
      </va-row>
      
      <!-- 빠른 액션 -->
      <va-row class="mb-6">
        <va-col :xs="12">
          <va-card>
            <va-card-content>
              <h3 class="mb-4">빠른 액션</h3>
              <div class="quick-actions">
                <router-link to="/mail">
                  <va-button size="large" class="mr-3 mb-2">
                    <va-icon name="send" class="mr-2" />
                    이메일 발송
                  </va-button>
                </router-link>
                <va-button size="large" preset="secondary" class="mr-3 mb-2">
                  <va-icon name="analytics" class="mr-2" />
                  통계 보기
                </va-button>
                <va-button size="large" preset="secondary" class="mb-2">
                  <va-icon name="settings" class="mr-2" />
                  설정
                </va-button>
              </div>
            </va-card-content>
          </va-card>
        </va-col>
      </va-row>
      
      <!-- 최근 이메일 목록 -->
      <va-row>
        <va-col :xs="12">
          <va-card>
            <va-card-content>
              <h3 class="mb-4">최근 발송 이메일</h3>
              
              <va-data-table
                :items="recentEmails"
                :columns="[
                  { key: 'to', label: '수신자' },
                  { key: 'subject', label: '제목' },
                  { key: 'status', label: '상태' },
                  { key: 'sentAt', label: '발송 시간' }
                ]"
                no-data-html="발송된 이메일이 없습니다."
              >
                <template #cell(status)="{ rowData }">
                  <va-badge
                    :color="getStatusColor(rowData.status)"
                    :text="getStatusText(rowData.status)"
                  />
                </template>
                
                <template #cell(sentAt)="{ rowData }">
                  {{ formatTime(rowData.sentAt) }}
                </template>
              </va-data-table>
            </va-card-content>
          </va-card>
        </va-col>
      </va-row>
    </div>
  </div>
</template>

<style scoped>
.dashboard-container {
  max-width: 1200px;
  margin: 0 auto;
}

.dashboard-header {
  text-align: center;
}

.display-5 {
  font-size: 2.5rem;
  font-weight: 300;
}

.stat-card {
  height: 100%;
  transition: transform 0.2s ease;
}

.stat-card:hover {
  transform: translateY(-2px);
}

.stat-content {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.stat-icon {
  flex-shrink: 0;
}

.stat-info {
  flex: 1;
}

.stat-number {
  font-size: 2rem;
  font-weight: 600;
  margin: 0;
  line-height: 1;
}

.stat-label {
  margin: 0.25rem 0 0 0;
  color: var(--va-secondary);
  font-size: 0.875rem;
}

.quick-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .stat-content {
    flex-direction: column;
    text-align: center;
    gap: 0.5rem;
  }
  
  .quick-actions {
    flex-direction: column;
  }
  
  .quick-actions .va-button {
    width: 100%;
    margin: 0 0 0.5rem 0;
  }
}
</style>