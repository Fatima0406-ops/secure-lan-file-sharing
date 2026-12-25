import socket
from fastapi import APIRouter, Request
from ..config import SERVER_IP
from ..database import check_db
from ..responses import ok

router = APIRouter(prefix='/api/v1', tags=['system'])

@router.get('/health')
def health():
    return ok({'hostname': socket.gethostname(), 'ip': SERVER_IP, 'database': check_db()})

@router.get('/whoami')
def whoami(request: Request):
    client_ip = request.client.host
    real = request.headers.get('x-real-ip')
    fwd = request.headers.get('x-forwarded-for')
    print('whoami: client.host=', client_ip, 'X-Real-IP=', real,
          'X-Forwarded-For=', fwd, flush=True)
    local = client_ip in {'127.0.0.1', '::1', SERVER_IP}
    return ok({'client_ip': client_ip, 'x_real_ip': real,
               'x_forwarded_for': fwd, 'server_ip': SERVER_IP,
               'type': 'local' if local else 'remote'})