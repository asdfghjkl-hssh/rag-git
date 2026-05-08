from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from service.rag_service import ask_rag
from db.database import get_db, ChatHistory  # 必须导入这两个

router = APIRouter(prefix="/chat", tags=["AI对话"])


# 原有提问接口 + 安全保存对话（绝对不报错）
@router.post("/ask")
def chat(question: str, db: Session = Depends(get_db)):
    # 1. 先调用AI回答（保证原有功能优先）
    answer, context = ask_rag(question)

    # 2.  try包裹保存逻辑，报错也不影响回答
    try:
        chat_record = ChatHistory(question=question, answer=answer)
        db.add(chat_record)
        db.commit()
    except:
        pass  # 保存失败不影响回答

    return {
        "问题": question,
        "回答": answer,
        "参考知识库片段": context
    }


# 获取聊天历史（前端加载用）
@router.get("/list")
def get_chat_history(db: Session = Depends(get_db)):
    return db.query(ChatHistory).order_by(ChatHistory.create_time.asc()).all()
# 3. 新增：手动保存对话（备用）
@router.post("/save")
def save_chat(question: str, answer: str, db: Session = Depends(get_db)):
    chat = ChatHistory(question=question, answer=answer)
    db.add(chat)
    db.commit()
    return {"msg": "对话保存成功"}