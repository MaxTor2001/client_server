from spinners import run_spinner
from connection_printer import print_connection_info
import socket
import os, time

CLEAR = "cls" if os.name == "nt" else "clear"
os.system(CLEAR)
# os.system("ipconfig") # запустить если не знаешь свой IP-адрес

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(("192.168.50.200", 8080))
s.listen(10)
stop_event = run_spinner()  # Запуск spinner
conn, addr = s.accept()
stop_event.set()

print_connection_info(conn, addr)  # Print connection info once

data = b""
while not data.endswith(b"\r\n\r\n"):
    try:
        chunk = conn.recv(1024)
        if not chunk:  
            break
        data += chunk
    except KeyboardInterrupt:
        print("\nServer stopped")
        break

print("Received Data:")
try:
    print(f"📨 \033[35m{data.decode()}\033[0m")  # data - полученные данные
except UnicodeDecodeError:
    print(f"📨 \033[35m{data.decode()}\033[0m")  # data - полученные данные

if conn:
    text = "Не приветкай мне тут!!!"
    conn.sendall(text.encode()) 
    conn.close()
s.close()
