from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# 本地SQLite文件（项目根目录自动生成）
SQLALCHEMY_DATABASE_URL = "sqlite:///./local_kb.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 1. 笔记表
class Note(Base):
    __tablename__ = "notes"
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, comment="笔记内容")
    create_time = Column(DateTime, default=datetime.now)

# 2. 收藏对话表
class Conversation(Base):
    __tablename__ = "conversations"
    id = Column(Integer, primary_key=True, index=True)
    question = Column(Text, comment="用户问题")
    answer = Column(Text, comment="AI回答")
    create_time = Column(DateTime, default=datetime.now)

# 3. 知识库文件记录表
class KnowledgeFile(Base):
    __tablename__ = "knowledge_files"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, comment="上传的TXT文件名")
    upload_time = Column(DateTime, default=datetime.now)

class ChatHistory(Base):
    __tablename__ = "chat_history"
    id = Column(Integer, primary_key=True, index=True)
    question = Column(Text, comment="用户问题")
    answer = Column(Text, comment="AI回答")
    create_time = Column(DateTime, default=datetime.now)

# 创建所有表（运行一次就自动建表）
Base.metadata.create_all(bind=engine)

# 获取数据库会话
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()