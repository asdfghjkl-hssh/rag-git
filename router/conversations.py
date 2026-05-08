from fastapi import APIRouter
from db.database import get_db, Conversation

router = APIRouter(prefix="/conversations", tags=["收藏对话"])

# 保存对话
@router.post("/save")
def save_conversation(question: str, answer: str):
    db = next(get_db())
    chat = Conversation(question=question, answer=answer)
    db.add(chat)
    db.commit()
    return {"msg": "收藏成功"}

# 查看所有收藏
@router.get("/list")
def list_conversations():
    db = next(get_db())
    return db.query(Conversation).all()

# 删除收藏
@router.delete("/delete")
def delete_conversation(id: int):
    db = next(get_db())
    db.query(Conversation).filter(Conversation.id == id).delete()
    db.commit()
    return {"msg": "删除成功"}