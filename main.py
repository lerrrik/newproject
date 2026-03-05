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

def calculator():
    a = float(input("Введите число: "))
    b = float(input("Введите второе число: "))
    print(f"Сумма: {a + b}")
