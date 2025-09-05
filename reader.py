import pymem
import tkinter as tk
from tkinter import messagebox

process_name = "RobloxPlayerBeta.exe"
baseadress = 0x150AEA0
walkspeed_a_offset = 0x1dc

pm = pymem.Pymem(process_name)

def memread(address, offset):
    try:
        return pm.read_int(address + offset)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to read memory: {e}")
        return None

def getb_adress():
    try:
        return pm.baseadress
    except Exception as e:
        messagebox.showerror("Error", f"Failed to get base address: {e}")
        return None

def updlabel():
    base_addr = getb_adress()
    if base_addr is not None:
        current_walk_speed = memread(base_addr, walkspeed_a_offset)
        if current_walk_speed is not None:
            speed_label.config(text=f"Walk Speed: {current_walk_speed}")

root = tk.Tk()
root.title("lokalisering walkspeed reader")

speed_label = tk.Label(root, text="Walk Speed: ", font=("Helvetica", 16))
speed_label.pack(pady=10)

update_button = tk.Button(root, text="Update Speed", command=updlabel, font=("Helvetica", 16))
update_button.pack(pady=10)

root.mainloop()
