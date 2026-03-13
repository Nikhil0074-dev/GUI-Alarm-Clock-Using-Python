from datetime import datetime

def get_current_time_str():
    """Get current time as HH:MM:SS string"""
    return datetime.now().strftime("%H:%M:%S")

def parse_time_str(time_str):
    """Parse HH:MM:SS string to seconds since midnight"""
    try:
        h, m, s = map(int, time_str.split(':'))
        return h * 3600 + m * 60 + s
    except:
        return None

