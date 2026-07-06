import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.auth import get_current_user
from app.agents.graph import run_agent

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("", response_model=schemas.ChatResponse)
def chat(payload: schemas.ChatRequest, db: Session = Depends(get_db),
         current_user: models.User = Depends(get_current_user)):

    if payload.conversation_id:
        conv = db.query(models.Conversation).filter(
            models.Conversation.id == payload.conversation_id,
            models.Conversation.user_id == current_user.id,
        ).first()
        if not conv:
            raise HTTPException(status_code=404, detail="Conversation not found")
    else:
        title = payload.message[:50] + ("..." if len(payload.message) > 50 else "")
        conv = models.Conversation(user_id=current_user.id, title=title or "New conversation")
        db.add(conv)
        db.commit()
        db.refresh(conv)

    user_msg = models.Message(conversation_id=conv.id, role="user", content=payload.message)
    db.add(user_msg)
    db.commit()

    history = [
        {"role": m.role, "content": m.content}
        for m in db.query(models.Message).filter(models.Message.conversation_id == conv.id).all()
    ]

    final_state = run_agent(db, current_user.id, payload.message, history)
    reply = final_state.get("final_response", "Sorry, something went wrong.")
    trace = final_state.get("trace", [])

    assistant_msg = models.Message(
        conversation_id=conv.id, role="assistant", content=reply,
        agent_trace=json.dumps(trace),
    )
    db.add(assistant_msg)
    db.commit()

    return schemas.ChatResponse(conversation_id=conv.id, reply=reply, trace={"steps": trace})


@router.get("/conversations", response_model=list[schemas.ConversationOut])
def list_conversations(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return (
        db.query(models.Conversation)
        .filter(models.Conversation.user_id == current_user.id)
        .order_by(models.Conversation.created_at.desc())
        .all()
    )


@router.get("/conversations/{conversation_id}", response_model=schemas.ConversationDetail)
def get_conversation(conversation_id: int, db: Session = Depends(get_db),
                      current_user: models.User = Depends(get_current_user)):
    conv = db.query(models.Conversation).filter(
        models.Conversation.id == conversation_id, models.Conversation.user_id == current_user.id
    ).first()
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conv


@router.delete("/conversations/{conversation_id}")
def delete_conversation(conversation_id: int, db: Session = Depends(get_db),
                         current_user: models.User = Depends(get_current_user)):
    conv = db.query(models.Conversation).filter(
        models.Conversation.id == conversation_id, models.Conversation.user_id == current_user.id
    ).first()
    if not conv:
        raise HTTPException(status_code=404, detail="Conversation not found")
    db.delete(conv)
    db.commit()
    return {"ok": True}
