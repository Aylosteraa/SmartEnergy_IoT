from sqlalchemy.orm import Session
from app.db import models
from app.schemas.message_schema import MessageCreate
from app.repository import meter_repo
from datetime import datetime, timedelta, timezone
from typing import List

def create_message(db: Session, message_data: MessageCreate):
    message = models.Message(**message_data.dict())
    db.add(message)
    db.commit()
    db.refresh(message)
    return message

def get_user_messages(db: Session, user_id: int) -> List[models.Message]:
    return db.query(models.Message).filter(models.Message.user_id == user_id).order_by(models.Message.created_at.desc()).all()

def delete_message(db: Session, message_id: int):
    message = db.query(models.Message).filter(models.Message.id == message_id).first()
    if message:
        db.delete(message)
        db.commit()
    return message


def get_recent_warning_message_for_user_meter(db: Session, user_id: int, after_time: datetime):

    return (
        db.query(models.Message)
        .filter(
            models.Message.user_id == user_id,
            models.Message.created_at >= after_time,
            models.Message.is_warning == True
        )
        .first()
    )

def create_warning_messages_if_needed(db: Session, meter_id: int, warning_text: str):
    users = meter_repo.get_users_by_meter(db, meter_id)
    three_hours_ago = datetime.utcnow() - timedelta(hours=3)
    for user in users:
        recent_warning = get_recent_warning_message_for_user_meter(db, user.id, three_hours_ago)
        if not recent_warning:
            message_data = MessageCreate(
                user_id=user.id,
                content=warning_text,
                is_warning=True
            )
            create_message(db, message_data)

def get_recent_blackout_message_for_user_meter(db: Session, user_id: int, after_time: datetime):
    return (
        db.query(models.Message)
        .filter(
            models.Message.user_id == user_id,
            models.Message.created_at >= after_time,
            models.Message.is_blackout == True
        )
        .first()
    )

def create_blackout_warnings_if_needed(db: Session):
    now = datetime.now(timezone.utc)

    upcoming_start = now + timedelta(minutes=30)

    upcoming_blackouts = db.query(models.Blackout).filter(
        models.Blackout.start_time.between(now - timedelta(minutes=10), upcoming_start)
    ).all()

    for blackout in upcoming_blackouts:
        users = meter_repo.get_users_by_meter(db, blackout.meter_id)
        meter = db.query(models.Meter).filter(models.Meter.id == blackout.meter_id).first()

        for user in users:
            recent = get_recent_blackout_message_for_user_meter(db, user.id, now - timedelta(hours=1))
            if not recent:
                content = (
                 f"Заплановано відключення електроенергії о {(blackout.start_time  + timedelta(hours=3)).strftime('%H:%M')}, яке триватиме до {(blackout.end_time  + timedelta(hours=3)).strftime('%H:%M')}"
                )

                if meter and meter.has_solar_panel:
                    content += " Рекомендуємо переключитись на живлення від сонячної батареї."

                message_data = MessageCreate(
                    user_id=user.id,
                    content=content,
                    is_blackout=True
                )
                create_message(db, message_data)


def create_shutdown_message(db: Session, meter_id: int, is_shutdown: bool):
    meter = meter_repo.get_meter_by_id(db, meter_id)
    users = meter_repo.get_users_by_meter(db, meter.id)

    content = (
        "Призупинено електропостачання." if is_shutdown
        else "Відновлено електропостачання."
    )

    if is_shutdown and meter and meter.has_solar_panel:
        content += " Рекомендуємо переключитись на інше джерело постачання енергії."

    for user in users:
        message_data = MessageCreate(
            user_id=user.id,
            content=content,
            created_at=datetime.utcnow()
        )
    
        create_message(db, message_data)






