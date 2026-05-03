from tkinter import *

def calculate():
    result = int(e1.get()) * int(e2.get())
    output.delete(1.0, END)
    output.insert(END, result)

a = Tk()
a.title("Getting Started with Widgets")
a.geometry("400x300")

Label(a, text="This app multiplies two numbers").pack(pady=10)

Label(a, text="Enter First Number:").pack()
e1 = Entry(a)
e1.pack()

Label(a, text="Enter Second Number:").pack()
e2 = Entry(a)
e2.pack()

Button(a, text="Calculate Product", command=calculate).pack(pady=10)

output = Text(a, height=2, width=20)
output.pack()

a.mainloop()