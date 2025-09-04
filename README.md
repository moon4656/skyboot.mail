# SkyBoot Mail 📧

**SkyBoot Mail**은 FastAPI와 Vue.js를 기반으로 한 현대적인 이메일 발송 서비스입니다. JWT 인증, Postfix 메일 서버 연동, 그리고 직관적인 웹 인터페이스를 제공합니다.

## 🚀 주요 기능

- **사용자 인증**: JWT 토큰 기반 회원가입/로그인
- **이메일 발송**: Postfix를 통한 안정적인 메일 발송
- **현대적인 UI**: Vuestic UI 기반의 반응형 웹 인터페이스
- **토큰 관리**: 자동 토큰 갱신 및 인터셉터
- **대시보드**: 발송 통계 및 이메일 관리
- **템플릿**: 자주 사용하는 이메일 템플릿 제공

## 🏗️ 기술 스택

### 백엔드
- **Python 3.8+**
- **FastAPI**: 고성능 웹 프레임워크
- **SQLAlchemy**: ORM
- **PostgreSQL**: 데이터베이스
- **JWT**: 인증 토큰
- **Postfix**: 메일 서버
- **Docker**: 컨테이너화

### 프론트엔드
- **Vue.js 3**: 프론트엔드 프레임워크
- **Vuestic UI**: UI 컴포넌트 라이브러리
- **Pinia**: 상태 관리
- **Vue Router**: 라우팅
- **Axios**: HTTP 클라이언트
- **Vite**: 빌드 도구

## 📁 프로젝트 구조

```
skyboot.mail/
├── backend/                 # FastAPI 백엔드
│   ├── app.py              # 메인 애플리케이션
│   ├── database.py         # 데이터베이스 모델
│   ├── auth.py             # 인증 로직
│   ├── deps.py             # 의존성 주입
│   ├── config.py           # 설정 파일
│   ├── Dockerfile          # Docker 설정
│   └── requirements.txt    # Python 의존성
├── frontend/               # Vue.js 프론트엔드
│   ├── src/
│   │   ├── views/          # 페이지 컴포넌트
│   │   ├── stores/         # Pinia 스토어
│   │   ├── utils/          # 유틸리티
│   │   └── router/         # 라우터 설정
│   ├── package.json        # Node.js 의존성
│   └── vite.config.js      # Vite 설정
├── docker-compose.yml      # Docker Compose 설정
└── README.md              # 프로젝트 문서
```

## 🛠️ 설치 및 실행

### 사전 요구사항

- **Node.js 18+**
- **Python 3.8+**
- **PostgreSQL 12+**
- **Docker & Docker Compose** (선택사항)

### 1. 프로젝트 클론

```bash
git clone <repository-url>
cd skyboot.mail
```

### 2. 백엔드 설정

#### 가상환경 생성 및 활성화

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### 의존성 설치

```bash
pip install -r requirements.txt
```

#### 환경 변수 설정

`.env` 파일을 생성하고 다음 내용을 추가하세요:

```env
# 데이터베이스 설정
DATABASE_URL=postgresql://username:password@localhost:5432/skyboot_mail

# JWT 설정
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# SMTP 설정 (Postfix)
SMTP_HOST=localhost
SMTP_PORT=587
SMTP_USERNAME=your-smtp-username
SMTP_PASSWORD=your-smtp-password
SMTP_FROM_EMAIL=noreply@yourdomain.com
```

#### 데이터베이스 초기화

```bash
# PostgreSQL 데이터베이스 생성
createdb skyboot_mail

# 테이블 생성
python -c "from database import create_tables; create_tables()"
```

#### 백엔드 서버 실행

```bash
python app.py
```

백엔드 서버가 `http://localhost:8000`에서 실행됩니다.

### 3. 프론트엔드 설정

새 터미널을 열고:

```bash
cd frontend
```

#### 의존성 설치

```bash
npm install
```

#### 개발 서버 실행

```bash
npm run dev
```

프론트엔드 서버가 `http://localhost:5173`에서 실행됩니다.

### 4. Docker를 사용한 실행 (선택사항)

#### Docker Compose로 전체 스택 실행

```bash
docker-compose up -d
```

이 명령어는 다음 서비스들을 실행합니다:
- PostgreSQL 데이터베이스
- Postfix 메일 서버
- FastAPI 백엔드
- Vue.js 프론트엔드 (개발 모드)

## 🔧 개발 가이드

### API 문서

백엔드 서버 실행 후 다음 URL에서 API 문서를 확인할 수 있습니다:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 주요 API 엔드포인트

#### 인증
- `POST /auth/register` - 회원가입
- `POST /auth/login` - 로그인
- `POST /auth/refresh` - 토큰 갱신

#### 메일
- `POST /mail/send` - 이메일 발송

### 프론트엔드 라우트

- `/` - 홈페이지
- `/login` - 로그인
- `/register` - 회원가입
- `/dashboard` - 대시보드
- `/mail/send` - 메일 발송

### 환경별 설정

#### 개발 환경
- 백엔드: `http://localhost:8000`
- 프론트엔드: `http://localhost:5173`
- 데이터베이스: PostgreSQL (로컬)

#### 프로덕션 환경
- HTTPS 사용 필수
- 환경 변수로 민감한 정보 관리
- 데이터베이스 백업 설정
- 로그 모니터링 설정

## 🧪 테스트

### 백엔드 테스트

```bash
cd backend
pytest
```

### 프론트엔드 테스트

```bash
cd frontend
npm run test
```

## 📦 빌드 및 배포

### 프론트엔드 빌드

```bash
cd frontend
npm run build
```

빌드된 파일은 `frontend/dist` 디렉토리에 생성됩니다.

### Docker 이미지 빌드

```bash
# 백엔드
docker build -t skyboot-mail-backend ./backend

# 프론트엔드
docker build -t skyboot-mail-frontend ./frontend
```

## 🔒 보안 고려사항

- **JWT 시크릿 키**: 강력한 시크릿 키 사용
- **HTTPS**: 프로덕션에서 HTTPS 필수
- **환경 변수**: 민감한 정보는 환경 변수로 관리
- **CORS**: 적절한 CORS 설정
- **입력 검증**: 모든 사용자 입력 검증

## 🐛 문제 해결

### 자주 발생하는 문제

#### 1. 데이터베이스 연결 오류
```bash
# PostgreSQL 서비스 상태 확인
sudo systemctl status postgresql

# 데이터베이스 존재 여부 확인
psql -l
```

#### 2. 포트 충돌
```bash
# 포트 사용 중인 프로세스 확인
netstat -tulpn | grep :8000
netstat -tulpn | grep :5173
```

#### 3. 의존성 설치 오류
```bash
# Python 의존성 재설치
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# Node.js 의존성 재설치
rm -rf node_modules package-lock.json
npm install
```

#### 4. 메일 발송 오류
- Postfix 설정 확인
- SMTP 인증 정보 확인
- 방화벽 설정 확인

## 📝 라이센스

이 프로젝트는 MIT 라이센스 하에 배포됩니다.

## 🤝 기여하기

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 지원

문제가 발생하거나 질문이 있으시면 이슈를 생성해 주세요.

---

**SkyBoot Mail** - 현대적이고 안정적인 이메일 발송 솔루션 🚀
