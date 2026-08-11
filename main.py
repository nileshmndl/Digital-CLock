# import some libraries and modules

import time
import tkinter as tk 

root = tk.Tk()
root.title("Digital Clock")

def current_time():
    # Find current time and display on the clock 
    # update the time in every 100 milliseconds
    string = time.strftime("%H:%M:%S %p \n%D")
    label.config(text=string)
    label.after(100, current_time)


label = tk.Label(
    root,
    font=("Serif", 25, "bold"),
    background="#2b3618",
    foreground="white"
)

label.pack(anchor="center")

current_time()

# Main Execution

root.mainloop()