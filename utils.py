# utils.py
import config

def format_time(seconds):
    """Форматирует секунды в вид ММ:СС."""
    if seconds < 0:
        return "00:00"
    minutes = seconds // 60
    seconds_remainder = seconds % 60
    return f"{minutes:02d}:{seconds_remainder:02d}"

def get_app_info():
    return f"{config.APP_NAME} (v{config.VERSION})"
