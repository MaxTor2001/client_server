import socket
import os
from spinners import run_spinner
from connection_printer import print_connection_info


CLEAR = "cls" if os.name == "nt" else "clear"
IPv = socket.AF_INET
SOCK_TYPE = socket.SOCK_STREAM
HOST = "192.168.50.200"  # указать IP-адрес своего сервера
PORT = 8080
CONNECTIONS = 1
CLIENT_TIMEOUT = 3

# os.system("ipconfig") # запустить если не знаешь свой IP-адрес


def get_request(conn: socket.socket, addr: tuple):
    data = b""
    stop_event = run_spinner()  # Запуск spinner
    conn.settimeout(3)
    stop_event.set()
    print_connection_info(conn, addr)  # Print connection info once
    while not data.endswith(b"\r\n\r\n"):
        try:
            chunk = conn.recv(1024)
            if not chunk:
                data = b""
                return data

        except TimeoutError as e:
            print(f"{e}, client - {addr}")
            data = b""
            return data

        except socket.error as e:
            print(f"Socket error: {e}, client - {addr}")
            data = b""
            return data
    return data


def send_response(conn: socket.socket, addr: tuple):
    conn.sendall(b"OK!\r\n\r\n")
    print(f"This connection closed with client \033[92m{addr}\033[0m")


def handle_connections(conn: socket.socket, addr: tuple):
    try:
        data = get_request(conn, addr)
        if not data:
            raise ConnectionError
        send_response(conn, addr)
        if data:
            print("Received Data:")
            try:
                print(f"📨 {data.decode()}")
            except UnicodeDecodeError:
                print(f"📨 {data}")
    except (ConnectionAbortedError, BrokenPipeError, ConnectionResetError) as e:
        print("Connection was reset...")
    except KeyboardInterrupt:
        print("\nServer stopped, please restart server")
        conn.close()
    finally:
        conn.close()


def get_connections(sock: socket.socket):
    while True:
        conn, addr = sock.accept()
        conn.settimeout(CLIENT_TIMEOUT)
        handle_connections(conn, addr)


def main():
    os.system(CLEAR)
    with socket.socket(IPv, SOCK_TYPE) as sock:
        sock.bind((HOST, PORT))
        sock.listen(CONNECTIONS)
        get_connections(sock)


if __name__ == "__main__":
    main()
