import tkinter as tk
from tkinter import StringVar
import time
import pandas as pd
from datetime import datetime

class StudyTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Study Timer")
        self.root.geometry("300x250")
        self.root.configure(bg="black")
        self.root.wm_attributes('-transparentcolor', 'black')  # Set black as transparent
        
        self.timers = {"JE": 0, "Engg.": 0, "Apt.": 0, "UPSC": 0}
        self.main_timer = 0
        self.running_category = None
        self.running = False
        
        self.timer_vars = {category: StringVar(value="0s") for category in self.timers}
        self.main_timer_var = StringVar(value="Total: 0s")
        
        for category in self.timers:
            frame = tk.Frame(root, bg="black")
            frame.pack(pady=2, padx=5, fill=tk.X)
            label = tk.Label(frame, text=category, fg="white", bg="black", width=6)
            label.pack(side=tk.LEFT)
            time_label = tk.Label(frame, textvariable=self.timer_vars[category], fg="white", bg="black", width=6)
            time_label.pack(side=tk.LEFT, padx=5)
            btn_frame = tk.Frame(frame, bg="black")
            btn_frame.pack(side=tk.RIGHT)
            tk.Button(btn_frame, text="▶", command=lambda c=category: self.start_timer(c), bg="green", fg="white", width=3).pack(side=tk.LEFT)
            tk.Button(btn_frame, text="⏸", command=self.stop_timer, bg="red", fg="white", width=3).pack(side=tk.LEFT)
            tk.Button(btn_frame, text="⏹", command=lambda c=category: self.reset_timer(c), bg="yellow", fg="black", width=3).pack(side=tk.LEFT)
        
        frame = tk.Frame(root, bg="black")
        frame.pack(pady=5)
        tk.Label(frame, textvariable=self.main_timer_var, fg="white", bg="black").pack()
        tk.Button(frame, text="⏹", command=self.reset_main_timer, bg="yellow", fg="black").pack()
        
        self.update_timers()
    
    def update_timers(self):
        if self.running and self.running_category:
            self.timers[self.running_category] += 1
            self.timer_vars[self.running_category].set(f"{self.timers[self.running_category]}s")
            self.main_timer += 1
            self.main_timer_var.set(f"Total: {self.main_timer}s")
        self.root.after(1000, self.update_timers)
    
    def start_timer(self, category):
        self.running_category = category
        self.running = True
    
    def stop_timer(self):
        self.running = False
    
    def reset_timer(self, category):
        self.timers[category] = 0
        self.timer_vars[category].set("0s")
    
    def reset_main_timer(self):
        self.save_to_excel()
        self.main_timer = 0
        self.timers = {"JE": 0, "Engg.": 0, "Apt.": 0, "UPSC": 0}
        for category in self.timers:
            self.timer_vars[category].set("0s")
        self.main_timer_var.set("Total: 0s")
    
    def save_to_excel(self):
        data = {
            "Date": [datetime.now().strftime("%Y-%m-%d")],
            "Total Time (s)": [self.main_timer],
            **{category: [self.timers[category]] for category in self.timers}
        }
        df = pd.DataFrame(data)
        try:
            existing_df = pd.read_excel("study_timer_log.xlsx")
            df = pd.concat([existing_df, df], ignore_index=True)
        except FileNotFoundError:
            pass
        df.to_excel("study_timer_log.xlsx", index=False)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudyTimerApp(root)
    root.mainloop()


