from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db.database import get_db
from chroma_config.chroma_db import get_chroma_collection
from file_upload.file_parser import parse_txt_file
from router import chat,conversations,knowledge_base,notes
app = FastAPI(title="本地个人知识库RAG")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 本地运行允许所有请求
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(knowledge_base.router)
app.include_router(chat.router)
app.include_router(notes.router)
app.include_router(conversations.router)
# 测试接口：验证所有组件正常运行
@app.get("/")
def test_init():
    # 1. 测试数据库
    db = next(get_db())
    # 2. 测试Chroma向量库
    collection = get_chroma_collection()
    # 3. 测试TXT解析
    test_chunks = parse_txt_file(file_content="测试文本1\n\n测试文本2".encode("utf-8"))

    return {
        "status": "✅ 第一步+第二步初始化成功",
        "sqlite数据库": "已创建 local_kb.db",
        "chroma向量库": "已创建 chroma_db 文件夹",
        "txt解析测试": test_chunks
    }
@app.get("/testa")
def home():
    return {"msg": "RAG项目运行成功！打开 http://127.0.0.1:8000/docs 测试所有接口"}