from tkinter import *
from tkinter import messagebox

def login():
    if username.get() == "admin" and password.get() == "admin123":
        messagebox.showinfo("Success", "Login Successful")
    else:
        messagebox.showerror("Error", "Invalid Credentials")

root = Tk()
root.title("Login")

username = Entry(root)
username.pack()

password = Entry(root, show="*")
password.pack()

Button(root, text="Login", command=login).pack()

root.mainloop()
