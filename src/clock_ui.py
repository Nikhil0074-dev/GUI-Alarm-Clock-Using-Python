import tkinter as tk
from tkinter import ttk
import time

class ClockUI:
    def __init__(self, parent, alarm_time, set_alarm_callback, stop_alarm_callback):
        self.parent = parent
        self.set_alarm_callback = set_alarm_callback
        self.stop_alarm_callback = stop_alarm_callback
        self.alarm_time = alarm_time
        
        self.setup_ui()
        self.update_clock()
        
    def setup_ui(self):
        # Title
        title = tk.Label(self.parent, text="Alarm Clock", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Current time display
        self.clock_label = tk.Label(self.parent, text="00:00:00", font=("Arial", 20))
        self.clock_label.pack(pady=10)
        
        # Alarm time display
        tk.Label(self.parent, text="Set Alarm Time (HH:MM:SS):", font=("Arial", 12)).pack(pady=5)
        
        self.alarm_entry = tk.Entry(self.parent, font=("Arial", 14), width=10, justify="center")
        self.alarm_entry.insert(0, self.alarm_time)
        self.alarm_entry.pack(pady=5)
        
        # Buttons
        button_frame = tk.Frame(self.parent)
        button_frame.pack(pady=20)
        
        self.set_button = tk.Button(button_frame, text="Set Alarm", command=self.on_set_alarm,
                                   bg="green", fg="white", font=("Arial", 12), width=12)
        self.set_button.pack(side=tk.LEFT, padx=10)
        
        self.stop_button = tk.Button(button_frame, text="Stop Alarm", command=self.stop_alarm_callback,
                                    bg="red", fg="white", font=("Arial", 12), width=12)
        self.stop_button.pack(side=tk.LEFT, padx=10)
        
        # Status
        self.status_label = tk.Label(self.parent, text="Ready", font=("Arial", 12), fg="blue")
        self.status_label.pack(pady=10)
    
    def on_set_alarm(self):
        alarm_time = self.alarm_entry.get().strip()
        self.set_alarm_callback(alarm_time)
    
    def update_alarm_display(self, alarm_time):
        self.alarm_entry.delete(0, tk.END)
        self.alarm_entry.insert(0, alarm_time)
    
    def update_status(self, status):
        self.status_label.config(text=status)
    
    def update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        self.clock_label.config(text=current_time)
        self.parent.after(1000, self.update_clock)

