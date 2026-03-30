import socket
import tkinter as tk
from tkinter import messagebox

HOST = 'localhost'
PORT = 50007

def send_message():
    login = login_entry.get()
    message = message_entry.get()
    
    if not login:
        messagebox.showerror("Ошибка", "Введите логин")
        return
    
    if not message:
        messagebox.showerror("Ошибка", "Введите сообщение")
        return
    
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))
        s.sendall(f"{login}: {message}".encode())
        s.close()
        message_entry.delete(0, tk.END)
    except:
        messagebox.showerror("Ошибка", "Не удалось подключиться к серверу")

root = tk.Tk()
root.title("Чат-клиент")
root.geometry("400x250")

tk.Label(root, text="Логин:").pack(pady=5)
login_entry = tk.Entry(root)
login_entry.pack(pady=5)

tk.Label(root, text="Сообщение:").pack(pady=5)
message_entry = tk.Entry(root, width=50)
message_entry.pack(pady=5)

send_btn = tk.Button(root, text="Отправить", command=send_message)
send_btn.pack(pady=10)

root.mainloop()