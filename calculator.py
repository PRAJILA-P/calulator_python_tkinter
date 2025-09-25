import math
from tkinter import *

root = Tk()
root.title("calculator")
root.geometry("400x500")  

i = 0


display = Entry(root, font=("Arial", 24))
display.pack(fill=BOTH, ipadx=8, ipady=8, padx=5, pady=5)


btn_frame = Frame(root)
btn_frame.pack(expand=True, fill=BOTH)


def get_variable(num):
    global i
    display.insert(i, num)
    i += 1

def clear_all():
    display.delete(0, END)

def undo():
    entire_string = display.get()
    if len(entire_string):
        new_string = entire_string[:-1]
        clear_all()
        display.insert(0, new_string)
    else:
        clear_all()
        display.insert(0, "error")

def get_operation(opr):
    global i
    length = len(opr)
    display.insert(i, opr)
    i += length

def calculate():
    entire_string = display.get()
    try:
        result = eval(entire_string)
        clear_all()
        display.insert(0, result)
    except Exception:
        clear_all()
        display.insert(0, "ERROR")

def cal():
    get_string = display.get()
    try:
        get_string = int(get_string)
        clear_all()
        display.insert(0, math.factorial(get_string))
    except Exception:
        clear_all()
        display.insert(0, "ERROR")


buttons = [
    ["1","2","3","->","/","("],
    ["4","5","6","+","pi",")"],
    ["7","8","9","-","exp","x!"],
    ["0","AC","=","*","%","^2"]
]

for r, row in enumerate(buttons):
    for c, b in enumerate(row):
        if b.isdigit():
            Button(btn_frame, text=b, command=lambda x=b: get_variable(x), font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)
        elif b == "AC":
            Button(btn_frame, text=b, command=clear_all, font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)
        elif b == "=":
            Button(btn_frame, text=b, command=calculate, font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)
        elif b == "->":
            Button(btn_frame, text=b, command=undo, font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)
        elif b == "x!":
            Button(btn_frame, text=b, command=cal, font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)
        elif b == "pi":
            Button(btn_frame, text=b, command=lambda: get_operation("*3.14"), font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)
        elif b == "exp":
            Button(btn_frame, text=b, command=lambda: get_operation("**"), font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)
        elif b == "^2":
            Button(btn_frame, text=b, command=lambda: get_operation("**2"), font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)
        else:
            Button(btn_frame, text=b, command=lambda x=b: get_operation(x), font=("Arial", 18)).grid(row=r, column=c, sticky=N+S+E+W)




for r in range(len(buttons)):
    btn_frame.rowconfigure(r, weight=1)
for c in range(len(buttons[0])):
    btn_frame.columnconfigure(c, weight=1)

root.mainloop()
