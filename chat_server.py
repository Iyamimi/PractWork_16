import socket
from datetime import datetime
import threading

HOST = ""
PORT = 50007

def handle_client(conn, addr):
    while True:
        data = conn.recv(1024)
        if not data:
            break
        current_time = datetime.strftime(datetime.now(), "%Y.%m.%d %H:%M:%S")
        print(f"{current_time} ({addr[0]}): {data.decode('utf-8')}")
    conn.close()

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen(5)

while True:
    conn, addr = s.accept()
    threading.Thread(target=handle_client, args=(conn, addr)).start()