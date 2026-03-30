import socket

HOST = 'localhost'
PORT = 50007

login = input("Введите логин: ")

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
s.sendall(login.encode())

while True:
    message = input()
    if message == 'end':
        break
    s.sendall(f"{login}: {message}".encode())

s.close()