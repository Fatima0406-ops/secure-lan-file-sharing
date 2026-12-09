import socket, sys

HOST = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
PORT = 9000
own_ips = {'127.0.0.1'}
if len(sys.argv) > 2:
    own_ips.add(sys.argv[2])

srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind((HOST, PORT))
srv.listen()
print('Listening on', HOST, PORT)

while True:
    conn, (cip, cport) = srv.accept()
    with conn:
        data = conn.recv(1024).decode(errors='replace')
        verdict = 'LOCAL' if cip in own_ips else 'REMOTE'
        print('Client', cip + ':' + str(cport), 'sent', repr(data), '->', verdict)
        conn.sendall(verdict.encode())
        conn.settimeout(120)
        try:
            conn.recv(1024)
        except socket.timeout:
            pass
        print('Client', cip + ':' + str(cport), 'disconnected')
