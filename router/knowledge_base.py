from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session
from service.rag_service import add_txt_to_chroma
from db.database import get_db, KnowledgeFile
from datetime import datetime

router = APIRouter(prefix="/knowledge", tags=["知识库"])

# 上传TXT文件（修复版）
@router.post("/upload")
async def upload_knowledge(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    # 存入Chroma向量库
    chunk_count = add_txt_to_chroma(content, file.filename)

    # 记录文件到SQLite
    db.add(KnowledgeFile(filename=file.filename, upload_time=datetime.now()))
    db.commit()

    return {"msg": "上传成功", "分段数量": chunk_count}

# 查看所有上传的文件
@router.get("/list")
def list_files(db: Session = Depends(get_db)):
    return db.query(KnowledgeFile).all()