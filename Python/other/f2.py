from tkinter import*  # imports everything from tkinter module
from functools import partial
tk = Tk()  # creates a window
tk.title("calculator")  # title
tk.geometry('250x350')
tk['background'] = '#ced8e2'  # hex code for color

holdNum = 0
clearHold = False
nums: list[tuple] = []
btns = []


def btnclick(event: int):
    global holdNum, clearHold
    if clearHold:
        nums.append((holdNum, z))
        holdNum = 0
        clearHold = False
    holdNum = holdNum*10 + event
    textbox.insert(END, event)  # inserts the number in the textbox


def clearbtn(event):
    textbox.delete(0.0, END)  # clears everything


def operation(event: str):
    global z, clearHold
    z = event
    clearHold = True
    textbox.insert(END, ' '+event+' ')


def equal(event):
    textbox.delete(0.0, END)
    # if z == "+":
    #     textbox.insert(0.0, f_num+s_num)
    # elif z == "-":
    #     textbox.insert(0.0, f_num-s_num)
    # elif z == "/":
    #     textbox.insert(0.0, f_num/s_num)
    # elif z == "*":
    #     textbox.insert(0.0, f_num*s_num)


def defineButtons(lst: list[list[tuple]], funcs: list):
    for i, row in enumerate(lst):
        yPos = 100+i*50
        for j, (item, f) in enumerate(row):
            func = partial(funcs[f], item)
            btn = Button(tk, width=5, height=2, text=item, font=(
                'Helvetica', 10), command=func)
            btn.place(x=25+j*50, y=yPos)
            btns.append(btn)


# textbox
textbox = Text(tk, height=1, width=18, bg="#f4f7fa",
               font=(20))  # defines a textbox
textbox.place(x=26, y=45)  # positions the textbox

# define buttons
defineButtons([
    [(7, 0), (8, 0), (9, 0), ("+", 1)],
    [(4, 0), (5, 0), (6, 0), ("-", 1)],
    [(1, 0), (2, 0), (3, 0), ("*", 1)],
    [("clear", 2), (0, 0), ("=", 3), ("/", 1)]
], [
    btnclick,
    operation,
    clearbtn,
    equal,
])

# start the GUI
tk.mainloop()
