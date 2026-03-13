# GUI Alarm Clock Using Python

## Project Overview

The GUI Alarm Clock is a Python application that allows users to set an alarm time and receive a notification or sound alert when the specified time is reached. The application includes a graphical user interface (GUI) that makes it easy to set and manage alarms.

This project demonstrates important programming concepts such as GUI development, time management, event handling, and sound alerts.

## Project Objectives

The main objectives of this project are:

- Create a graphical alarm clock interface
- Allow users to set a specific alarm time
- Trigger an alert or sound when the alarm time is reached
- Provide an easy-to-use interface for alarm management

## Key Features

1. **Graphical User Interface (GUI)**
   - Enter alarm time
   - Start or stop the alarm
   - View the current system time

2. **Set Alarm Time**
   - Enter hours, minutes, seconds
   - Continuous time checking

3. **Alarm Notification**
   - Sound alert (system beep)
   - Popup message

4. **Real-Time Clock Display**
   - Updates every second

## Technologies Used

- **Python Libraries**:
  - `tkinter` – for GUI interface
  - `datetime` – for time handling
  - `threading` – for background alarm checking
  - `winsound` – for alarm sound (Windows)
  - `json` – for data persistence

## Project File Structure

```
gui-alarm-clock/
├── README.md
├── main.py
├── assets/
│   └── alarm_sound.mp3 (optional)
├── src/
│   ├── clock_ui.py
│   ├── alarm_logic.py
│   └── time_utils.py
├── data/
│   └── alarms.json
└── tests/
    └── test_alarm.py
```

## How to Run

1. Open terminal in `gui-alarm-clock/`
2. Run: `python main.py`

## Learning Outcomes

- GUI development in Python
- Working with system time and scheduling
- Event-driven programming
- Threading for non-blocking operations

## Possible Future Improvements

- Multiple alarms
- Snooze feature
- Alarm labels
- Desktop notifications

