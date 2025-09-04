import smtplib
from email.mime.text import MIMEText

from fastapi import APIRouter, Depends, HTTPException
import models, schemas
from core.config import settings
from deps import get_current_user

router = APIRouter()


@router.post("/send")
def send_mail(mail: schemas.MailSend, current_user: models.User = Depends(get_current_user)):
    """
    메일을 발송합니다.

    Args:
        mail (schemas.MailSend): 메일 정보 (수신자, 제목, 본문)
        current_user (models.User, optional): 현재 로그인된 사용자. Defaults to Depends(get_current_user).

    Raises:
        HTTPException: 메일 발송 실패 시 500 에러 발생

    Returns:
        dict: 성공 메시지
    """
    msg = MIMEText(mail.body)
    msg["Subject"] = mail.subject
    msg["From"] = current_user.email
    msg["To"] = mail.recipient

    try:
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as smtp:
            smtp.send_message(msg)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to send email: {e}")

    return {"message": "Email sent successfully"}