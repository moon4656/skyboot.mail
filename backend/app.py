from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from api import auth, mail
from core.config import settings

# 데이터베이스 테이블 생성
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="FastAPI + Vuestic + Postfix 메일 발송 MVP",
    version=settings.VERSION,
    debug=settings.DEBUG
)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 실제 프로덕션에서는 특정 도메인만 허용해야 합니다.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    """
    루트 엔드포인트. 서버가 동작 중인지 확인합니다.
    """
    return {"message": "Welcome to the MVP Mail Server"}

# API 라우터 추가
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(mail.router, prefix="/mail", tags=["mail"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)