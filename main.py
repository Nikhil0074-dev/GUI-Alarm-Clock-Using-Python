import tkinter as tk
from tkinter import messagebox
import threading
import json
import os
import time
from src.clock_ui import ClockUI
from src.time_utils import get_current_time_str

class AlarmClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GUI Alarm Clock")
        self.root.geometry("400x300")
        
        # Data file
        self.data_file = "data/alarms.json"
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        
        # Load saved alarm if exists
        self.alarm_time = self.load_alarm()
        
        # UI
        self.ui = ClockUI(root, self.alarm_time, self.set_alarm, self.stop_alarm)
        
        # Alarm logic
        self.alarm_thread = None
        self.alarm_active = False
        
    def load_alarm(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    return data.get('alarm_time', '')
            except:
                pass
        return ''
    
    def save_alarm(self, alarm_time):
        data = {'alarm_time': alarm_time}
        with open(self.data_file, 'w') as f:
            json.dump(data, f)
    
    def set_alarm(self, alarm_time):
        if not alarm_time:
            messagebox.showerror("Error", "Please enter alarm time in HH:MM:SS format")
            return
        
        self.alarm_time = alarm_time
        self.save_alarm(alarm_time)
        self.ui.update_alarm_display(alarm_time)
        
        if self.alarm_active:
            self.stop_alarm()
        
        self.alarm_active = True
        self.alarm_thread = threading.Thread(target=self.check_alarm, daemon=True)
        self.alarm_thread.start()
        self.ui.update_status("Alarm Active")
    
    def stop_alarm(self):
        self.alarm_active = False
        self.alarm_thread = None
        self.ui.update_status("Alarm Stopped")
    
    def check_alarm(self):
        while self.alarm_active:
            current_time = get_current_time_str()
            if current_time == self.alarm_time:
                self.trigger_alarm()
                break
            time.sleep(1)
    
    def trigger_alarm(self):
        self.root.after(0, lambda: messagebox.showinfo("Alarm!", "Wake up!"))
        import winsound
        winsound.Beep(1000, 2000)
        self.alarm_active = False
        self.root.after(0, lambda: self.ui.update_status("Alarm Triggered"))

if __name__ == "__main__":
    root = tk.Tk()
    app = AlarmClockApp(root)
    root.mainloop()
