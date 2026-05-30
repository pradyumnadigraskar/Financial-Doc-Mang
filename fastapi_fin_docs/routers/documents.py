from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from typing import List
import os
import shutil
from database import get_db
from models import Document, User, RoleEnum
from schemas import DocumentResponse
from services.auth_service import get_current_user, require_role
from services.rag_service import index_document

router = APIRouter(prefix="/documents", tags=["Documents"])
UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    title: str = Form(...),
    company_name: str = Form(...),
    document_type: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([RoleEnum.admin, RoleEnum.analyst]))
):
    file_location = f"{UPLOAD_DIR}/{file.filename}"
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    new_doc = Document(
        title=title,
        company_name=company_name,
        document_type=document_type,
        uploaded_by=current_user.id,
        file_path=file_location
    )
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    
    # Trigger RAG Indexing
    metadata = {"title": title, "company_name": company_name, "type": document_type}
    index_document(file_location, new_doc.document_id, metadata)
    
    return new_doc

@router.get("/", response_model=List[DocumentResponse])
def get_documents(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Document).all()