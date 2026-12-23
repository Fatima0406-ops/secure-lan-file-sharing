import os, uuid
from fastapi import APIRouter, Depends, HTTPException , Form, Request, UploadFile
from fastapi.responses import FileResponse
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..config import UPLOAD_DIR, MAX_UPLOAD_BYTES
from ..database import get_db
from ..models import StoredFile, FileEvent, User
from ..responses import ok
from ..schemas import RenameIn
from ..security import get_current_user

router = APIRouter(prefix='/api/v1/files', tags=['files'])

def log_event(db, user, file_id, name, action, request):
    db.add(FileEvent(user_id=user.id, file_id=file_id, filename=name, action=action, client_ip=request.client.host))

def own_file(db, user, file_id):
    rec = db.get(StoredFile, file_id)
    if rec is None or rec.owner_id != user.id:
        raise HTTPException(404, 'File not found')
    return rec

def file_out(r):
    return {'id': r.id, 'name': r.original_name, 'description': r.description,
            'category': r.category, 'size': r.size_bytes,
            'type': r.content_type, 'uploaded_at': r.created_at}


@router.post('')
def upload(request: Request, file: UploadFile,  title: str = Form(''),description: str = Form(''), category: str = Form(''),user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if len(title) > 255 or len(description) > 500 or len(category) > 50:
        raise HTTPException(400, 'Field too long')
    data = file.file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(400, 'File too large')
    stored = uuid.uuid4().hex
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    with open(os.path.join(UPLOAD_DIR, stored), 'wb') as f:
        f.write(data)
    rec = StoredFile(owner_id=user.id,
                original_name=os.path.basename(title.strip() or file.filename or 'file'),
                description=description.strip() or None,
                category=category.strip() or None,
                stored_name=stored, size_bytes=len(data),
                content_type=file.content_type or 'application/octet-stream')
    db.add(rec)
    db.flush()
    log_event(db, user, rec.id, rec.original_name, 'upload', request)
    db.commit()
    return ok(file_out(rec), 201)

@router.get('')
def list_files(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = db.scalars(select(StoredFile).where(StoredFile.owner_id == user.id)).all()
    return ok([file_out(r) for r in rows])

@router.get('/history')
def history(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    q = select(FileEvent).where(FileEvent.user_id == user.id).order_by(FileEvent.id.desc())
    return ok([{'action': e.action, 'file': e.filename, 'ip': e.client_ip, 'at': e.created_at} for e in db.scalars(q).all()])

@router.get('/{file_id}/download')
def download(file_id: int, request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rec = own_file(db, user, file_id)
    log_event(db, user, rec.id, rec.original_name, 'download', request)
    db.commit()
    return FileResponse(os.path.join(UPLOAD_DIR, rec.stored_name), filename=rec.original_name, media_type=rec.content_type)

@router.patch('/{file_id}')
def rename(file_id: int, body: RenameIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rec = own_file(db, user, file_id)
    rec.original_name = os.path.basename(body.name)
    db.commit()
    return ok(file_out(rec))

@router.delete('/{file_id}')
def delete(file_id: int, request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rec = own_file(db, user, file_id)
    path = os.path.join(UPLOAD_DIR, rec.stored_name)
    log_event(db, user, rec.id, rec.original_name, 'delete', request)
    db.delete(rec)
    db.commit()
    if os.path.exists(path):
        os.remove(path)
    return ok({'deleted': file_id})
