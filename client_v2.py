import socket
import os
import time

os.system("clear")

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect(("192.168.50.200", 8080))

text = b"Hello from client!!!"*(1024)

end = b"\r\n\r\n"

start, chunk_size = 0 ,1024
while True:
    chunk = text[start: start + chunk_size]
    if chunk:
        s.sendall(chunk)

    else:
        break

    start += chunk_size

# time.sleep(100)
s.sendall(end)
try:
    data = s.recv(1024)
    print(data.decode())
    if data == b"OK!\r\n\r\n":
        s.close()
        print("Data transfer completed!!!")
except ConnectionResetError:
    print("Connection reset by server. Closing socket...")
    s.close()
except KeyboardInterrupt:
    print("\nInterrupted by user. Closing socket...")
    s.close() 
