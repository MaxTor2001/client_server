###############################################################################
import time
import itertools
import threading


def progress_bar(percent, width=30):
    filled = int(width * percent // 100)
    bar = "█" * filled + "░" * (width - filled)
    print(f"\r|{bar}| {percent:3d}%", end="", flush=True)


def spinner(stop_event):
    """Функция spinner, работающая до события stop_event"""
    spinner = itertools.cycle("|/-\\")
    print("\033[32mServer start, waiting for connection......\033[0m\n")

    while not stop_event.is_set():
        sym = next(spinner)
        print(f"\033[36m\rWaiting... {sym}\033[0m", end="", flush=True)
        time.sleep(0.2)
    else:
        print()
        print(f"\033[36m\nThe connection is being established... {sym}\033[0m")
        for i in range(101):
            progress_bar(i)
            time.sleep(0.01)
        print()

def run_spinner():
    """Запуск spinner в отдельном потоке"""
    stop_event = threading.Event()
    threading.Thread(target=spinner, args=(stop_event,)).start()
    return stop_event


###############################################################################
