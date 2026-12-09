import bcrypt, jwt
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, Request
from sqlalchemy.orm import Session
from .config import JWT_SECRET, JWT_EXPIRE_MINUTES
from .database import get_db
from .models import User

def hash_password(p):
    return bcrypt.hashpw(p.encode(), bcrypt.gensalt()).decode()

def verify_password(p, h):
    return bcrypt.checkpw(p.encode(), h.encode())

def create_token(user):
    t = datetime.now(timezone.utc)
    claims = {'sub': str(user.id), 'role': user.role, 'iat': t, 'exp': t + timedelta(minutes=JWT_EXPIRE_MINUTES)}
    return jwt.encode(claims, JWT_SECRET, algorithm='HS256')

def get_current_user(request: Request, db: Session = Depends(get_db)) -> User:
    token = request.cookies.get('token')
    if not token:
        raise HTTPException(401, 'Not logged in')
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=['HS256'])
    except jwt.PyJWTError:
        raise HTTPException(401, 'Invalid or expired token')
    user = db.get(User, int(payload['sub']))
    if user is None:
        raise HTTPException(401, 'User no longer exists')
    return user

def require_admin(user: User = Depends(get_current_user)) -> User:
    if user.role != 'admin':
        raise HTTPException(403, 'Admin only')
    return user
