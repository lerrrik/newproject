# main.py
import config
from utils import get_app_info
# import rich  # пока закомментируем

def main():
    print(get_app_info())
    print(f"Таймер по умолчанию: {config.DEFAULT_TIMER} сек.")
    # Здесь будет основная логика

if __name__ == "__main__":
    main()
import time

def timer():
    seconds = int(input("Введите секунды: "))
    for i in range(seconds, 0, -1):
        print(f"{i} сек")
        time.sleep(1)
    print("Время вышло!")
