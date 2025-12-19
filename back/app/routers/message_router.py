from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.repository.message_repo import create_message, get_user_messages, delete_message
from app.schemas.message_schema import MessageCreate, MessageResponse
from app.db import models
from app.routers.user_router import get_current_user

router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)

@router.post("/create", response_model=MessageResponse)
def create_new_message(message: MessageCreate, db: Session = Depends(get_db)):
    return create_message(db, message)

@router.get("/user/{user_id}", response_model=List[MessageResponse])
def get_messages_for_user(user_id: int, db: Session = Depends(get_db)):
    return get_user_messages(db, user_id)

@router.delete("/{message_id}", response_model=MessageResponse)
def delete_message_by_id(message_id: int, db: Session = Depends(get_db)):
    deleted_message = delete_message(db, message_id)
    if not deleted_message:
        raise HTTPException(status_code=404, detail="Message not found")
    return deleted_message
