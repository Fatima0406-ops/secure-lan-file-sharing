from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..config import COOKIE_SECURE, JWT_EXPIRE_MINUTES
from ..crypto import encrypt_text, decrypt_text
from ..database import get_db
from ..models import User
from ..responses import ok
from ..schemas import RegisterIn, LoginIn, ChangePasswordIn
from ..security import hash_password, verify_password, create_token, get_current_user

router = APIRouter(prefix='/api/v1/auth', tags=['auth'])

def user_out(u):
    phone = decrypt_text(u.phone_encrypted) if u.phone_encrypted else None
    return {'id': u.id, 'email': u.email, 'role': u.role, 'phone': phone}

@router.post('/register')
def register(body: RegisterIn, db: Session = Depends(get_db)):
    if db.scalar(select(User).where(User.email == body.email)):
        raise HTTPException(400, 'Email already registered')
    enc = encrypt_text(body.phone) if body.phone else None
    u = User(email=body.email, password_hash=hash_password(body.password), phone_encrypted=enc)
    db.add(u)
    db.commit()
    db.refresh(u)
    return ok(user_out(u), 201)

@router.post('/login')
def login(body: LoginIn, db: Session = Depends(get_db)):
    u = db.scalar(select(User).where(User.email == body.email))
    if u is None or not verify_password(body.password, u.password_hash):
        raise HTTPException(401, 'Wrong email or password')
    resp = ok(user_out(u))
    resp.set_cookie('token', create_token(u), httponly=True, secure=COOKIE_SECURE,
                    samesite='strict', max_age=JWT_EXPIRE_MINUTES * 60)
    return resp

@router.post('/logout')
def logout():
    resp = ok({'logged_out': True})
    resp.delete_cookie('token')
    return resp

@router.get('/me')
def me(user: User = Depends(get_current_user)):
    return ok(user_out(user))

@router.put('/password')
def change_password(body: ChangePasswordIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not verify_password(body.old_password, user.password_hash):
        raise HTTPException(400, 'Old password is wrong')
    user.password_hash = hash_password(body.new_password)
    db.commit()
    return ok({'changed': True})
