from tkinter import *
import sqlite3
from tkinter import messagebox

root = Tk()
root.title("Student Management Portal")
root.geometry("700x500")

def add_student():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students(name, department, semester, phone) VALUES(?,?,?,?)",
        (
            name_entry.get(),
            dept_entry.get(),
            sem_entry.get(),
            phone_entry.get()
        )
    )

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Student Added")

def view_students():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()

    student_list.delete(0, END)

    for row in rows:
        student_list.insert(
            END,
            f"{row[0]} | {row[1]} | {row[2]} | Sem {row[3]}"
        )

    conn.close()

Label(root, text="Name").pack()
name_entry = Entry(root)
name_entry.pack()

Label(root, text="Department").pack()
dept_entry = Entry(root)
dept_entry.pack()

Label(root, text="Semester").pack()
sem_entry = Entry(root)
sem_entry.pack()

Label(root, text="Phone").pack()
phone_entry = Entry(root)
phone_entry.pack()

Button(root, text="Add Student", command=add_student).pack()
Button(root, text="View Students", command=view_students).pack()

student_list = Listbox(root, width=80)
student_list.pack()

root.mainloop()
