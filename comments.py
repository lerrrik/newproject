"""
Модуль с комментариями
"""
def show_info():
    print("Информация о проекте")
def show_version():
    import config
    print(f"Версия: {config.VERSION}")
