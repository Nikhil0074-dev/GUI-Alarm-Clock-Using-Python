# Alarm logic module
# Main logic handled in main.py for integration with UI and threading

def is_alarm_time_match(current_time, set_time):
    """Check if current time matches set alarm time"""
    return current_time == set_time
