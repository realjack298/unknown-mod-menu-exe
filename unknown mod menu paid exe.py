import os
import shutil
import tkinter as tk
from tkinter import messagebox
import winsound
from pathlib import Path

# List of valid keys
VALID_KEYS = [
    "A1B-2C3-D4E-5F6", "G7H-8I9-J0K-L1M", "N2O-P3Q-R4S-T5U",
    "V6W-X7Y-Z8A-B9C", "D0E-F1G-H2I-J3K"
    # add the rest...
]

# Path to your DLL
DLL_PATH = "unknown mod menu.dll"  # Place the DLL in the same folder as this script

# Automatic install to Plugins folder (no dialog)
def install_plugin():
    # Define destination folder (example: same folder as script + Plugins)
    plugins_dir = Path(__file__).parent / "Plugins"
    if not plugins_dir.exists():
        os.makedirs(plugins_dir)  # create folder if it doesn't exist

    if os.path.exists(DLL_PATH):
        shutil.copy(DLL_PATH, plugins_dir)
        messagebox.showinfo("Success", f"{DLL_PATH} installed successfully in {plugins_dir}!")
    else:
        messagebox.showerror("Error", "DLL missing!")

# Start the mod menu GUI
def start_mod_menu():
    warning_window.destroy()
    
    mod_window = tk.Tk()
    mod_window.title("Unknown Mod Menu Paid")
    mod_window.geometry("500x300")
    mod_window.configure(bg="blue")

    tk.Label(mod_window, text="Hello! This is Unknown Mod Menu Paid", fg="white", bg="blue", font=("Arial", 14)).pack(pady=20)
    tk.Label(mod_window, text="Please put your key below:", fg="white", bg="blue").pack()

    key_entry = tk.Entry(mod_window, width=40)
    key_entry.pack(pady=10)

    def check_key():
        entered = key_entry.get()
        if entered in VALID_KEYS:
            messagebox.showinfo("Success", "Please wait, we are putting the mod in your plugins...")
            install_plugin()
        else:
            messagebox.showerror("Error", "Invalid key. Please try again.")

    tk.Button(mod_window, text="Submit Key", command=check_key).pack(pady=10)
    mod_window.mainloop()

# Fake blue screen (small window, realistic)
def show_fake_blue_screen():
    global blue_window
    blue_window = tk.Tk()
    blue_window.title("Security Alert!")
    blue_window.geometry("600x300+400+200")  # small window
    blue_window.configure(bg="#0000AA")  # Classic blue

    # Play Windows error sound
    winsound.MessageBeep(winsound.MB_ICONHAND)

    warning_text = """
*** Windows Security Alert ***

Your computer is at risk!
Potential virus detected!

Please contact support immediately.
"""
    tk.Label(blue_window, text=warning_text, font=("Segoe UI", 14), fg="white", bg="#0000AA", justify="center").pack(expand=True)

    def continue_to_mod():
        blue_window.destroy()
        show_smart_screen()

    tk.Button(blue_window, text="Run Anyway", font=("Segoe UI", 12), command=continue_to_mod, bg="lightgray").pack(pady=20)
    blue_window.mainloop()

# Fake SmartScreen warning
def show_smart_screen():
    global warning_window
    warning_window = tk.Tk()
    warning_window.title("Windows protected your PC")
    warning_window.geometry("500x200+450+250")
    warning_window.configure(bg="white")

    tk.Label(warning_window, text="Windows protected your PC", font=("Segoe UI", 16, "bold")).pack(pady=10)
    tk.Label(warning_window, text="Windows SmartScreen prevented an unrecognized app from starting.", wraplength=450).pack(pady=5)
    tk.Label(warning_window, text="This app is unknown and might be unsafe.", wraplength=450).pack(pady=5)

    tk.Button(warning_window, text="Run anyway", command=start_mod_menu, bg="lightgray").pack(pady=15)
    warning_window.mainloop()

# Start the sequence
show_fake_blue_screen()
