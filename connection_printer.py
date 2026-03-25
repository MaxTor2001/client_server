import time


def print_connection_info(conn, addr):
    # Вывод информации о соединении
    print("✅ \033[32mThe connection is established \033[0m")
    time.sleep(2)
    print("Что находится в переменной conn:")
    print(f"📟 \033[36m{conn}\033[0m")
    print(f"\033[36m{type(conn)}\033[0m") # conn - информация о соединении 
    time.sleep(2)
    print("Что находится в переменной addr:")
    print(f"💻 \033[33m{addr}\033[0m")  # addr - адрес соединения
    print(f"\033[33m{type(addr)}\033[0m")
