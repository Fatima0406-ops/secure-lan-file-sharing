import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.environ['DATABASE_URL']
JWT_SECRET = os.environ['JWT_SECRET']
FERNET_KEY = os.environ['FERNET_KEY']
JWT_EXPIRE_MINUTES = int(os.getenv('JWT_EXPIRE_MINUTES', '20'))
COOKIE_SECURE = os.getenv('COOKIE_SECURE', 'false').lower() == 'true'
SERVER_IP = os.getenv('SERVER_IP', '127.0.0.1')
UPLOAD_DIR = os.getenv('UPLOAD_DIR', 'uploads')
MAX_UPLOAD_BYTES = int(os.getenv('MAX_UPLOAD_MB', '10')) * 1024 * 1024
