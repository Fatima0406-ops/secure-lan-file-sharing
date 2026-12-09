from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from ..responses import ok
from ..security import require_admin

router = APIRouter(prefix='/api/v1/admin', tags=['admin'])

@router.get('/users')
def list_users(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    rows = db.scalars(select(User)).all()
    return ok([{'id': u.id, 'email': u.email, 'role': u.role} for u in rows])
