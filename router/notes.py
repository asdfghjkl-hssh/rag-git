from fastapi import APIRouter
from db.database import get_db, Note

router = APIRouter(prefix="/notes", tags=["笔记"])

# 新建笔记
@router.post("/create")
def create_note(content: str):
    db = next(get_db())
    note = Note(content=content)
    db.add(note)
    db.commit()
    return {"msg": "保存成功"}

# 查看所有笔记
@router.get("/list")
def list_notes():
    db = next(get_db())
    return db.query(Note).all()

# 删除笔记
@router.delete("/delete")
def delete_note(id: int):
    db = next(get_db())
    db.query(Note).filter(Note.id == id).delete()
    db.commit()
    return {"msg": "删除成功"}