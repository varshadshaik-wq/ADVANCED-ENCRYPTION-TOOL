# main.py
import tkinter as tk
from tkinter import filedialog, messagebox
from encryption import encrypt_file, decrypt_file

def select_file():
    filename = filedialog.askopenfilename()
    file_entry.delete(0, tk.END)
    file_entry.insert(0, filename)

def encrypt_action():
    file_path = file_entry.get()
    password = password_entry.get()
    if not file_path or not password:
        messagebox.showerror("Error", "Please select a file and enter a password")
        return
    try:
        encrypt_file(file_path, file_path + ".enc", password)
        messagebox.showinfo("Success", "File encrypted successfully!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def decrypt_action():
    file_path = file_entry.get()
    password = password_entry.get()
    if not file_path or not password:
        messagebox.showerror("Error", "Please select a file and enter a password")
        return
    try:
        decrypt_file(file_path, file_path + ".dec", password)
        messagebox.showinfo("Success", "File decrypted successfully!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI Layout
root = tk.Tk()
root.title("Advanced Encryption Tool")
root.geometry("500x220")

tk.Label(root, text="Select File:").pack(pady=5)
file_entry = tk.Entry(root, width=60)
file_entry.pack()
tk.Button(root, text="Browse", command=select_file).pack(pady=5)

tk.Label(root, text="Enter Password:").pack(pady=5)
password_entry = tk.Entry(root, show="*", width=60)
password_entry.pack()

tk.Button(root, text="Encrypt", width=20, command=encrypt_action).pack(pady=10)
tk.Button(root, text="Decrypt", width=20, command=decrypt_action).pack()

root.mainloop()