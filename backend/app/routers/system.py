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
    client_ip = request.client.host                          # request kis IP se aayi
    local = client_ip in {'127.0.0.1', '::1', SERVER_IP}     # same PC?
    return ok({'client_ip': client_ip, 'server_ip': SERVER_IP,
               'type': 'local' if local else 'remote'})