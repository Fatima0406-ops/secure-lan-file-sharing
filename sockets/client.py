import socket, sys

ip = sys.argv[1]
msg = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 'hello'
try:
    with socket.create_connection((ip, 9000), timeout=5) as s:
        print('Connected from', s.getsockname(), 'to', s.getpeername())
        s.sendall(msg.encode())
        print('Server replied:', s.recv(1024).decode())
        if '--hold' in sys.argv:
            input('Connection open. Run netstat now, then press Enter...')
except ConnectionRefusedError:
    print('Connection refused')
