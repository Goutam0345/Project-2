from tkinter import *
import tkinter.messagebox
import math


calc_win = Tk()
calc_win.geometry("650x400+300+300")
calc_win.title("Scientific Calculator")

angle_mode = None

# number button handlers


def on_num1():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '1')


def on_num2():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '2')


def on_num3():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '3')


def on_num4():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '4')


def on_num5():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '5')


def on_num6():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '6')


def on_num7():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '7')


def on_num8():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '8')


def on_num9():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '9')


def on_num0():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, '0')


def clear_zero_prefix(*args):
    if screen.get() == '0':
        screen.delete(0, END)


def on_plus():
    pos = len(screen.get())
    screen.insert(pos, '+')


def on_minus():
    pos = len(screen.get())
    screen.insert(pos, '-' )


def on_multiply():
    pos = len(screen.get())
    screen.insert(pos, '*')


def on_divide():
    pos = len(screen.get())
    screen.insert(pos, '/')


def on_clear(*args):
    screen.delete(0, END)
    screen.insert(0, '0')


def on_sin():
    try:
        result = float(screen.get())
        if angle_mode is True:
            result = math.sin(math.radians(result))
        else:
            result = math.sin(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_cos():
    try:
        result = float(screen.get())
        if angle_mode is True:
            result = math.cos(math.radians(result))
        else:
            result = math.cos(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_tan():
    try:
        result = float(screen.get())
        if angle_mode is True:
            result = math.tan(math.radians(result))
        else:
            result = math.tan(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_arcsin():
    try:
        result = float(screen.get())
        if angle_mode is True:
            result = math.degrees(math.asin(result))
        else:
            result = math.asin(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_arccos():
    try:
        result = float(screen.get())
        if angle_mode is True:
            result = math.degrees(math.acos(result))
        else:
            result = math.acos(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_arctan():
    try:
        result = float(screen.get())
        if angle_mode is True:
            result = math.degrees(math.atan(result))
        else:
            result = math.atan(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_power():
    pos = len(screen.get())
    screen.insert(pos, '**')


def on_round():
    try:
        result = float(screen.get())
        result = round(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_log10():
    try:
        result = float(screen.get())
        result = math.log10(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_factorial():
    try:
        result = float(screen.get())
        result = math.factorial(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_sqrt():
    try:
        result = float(screen.get())
        result = math.sqrt(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_dot():
    pos = len(screen.get())
    screen.insert(pos, '.')


def on_pi():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, str(math.pi))


def on_e():
    if screen.get() == '0':
        screen.delete(0, END)
    pos = len(screen.get())
    screen.insert(pos, str(math.e))


def on_open_bracket():
    pos = len(screen.get())
    screen.insert(pos, '(')


def on_close_bracket():
    pos = len(screen.get())
    screen.insert(pos, ')')


def on_backspace():
    pos = len(screen.get())
    current_text = str(screen.get())
    if current_text == '':
        screen.insert(0, '0')
    elif current_text == ' ':
        screen.insert(0, '0')
    elif current_text == '0':
        pass
    else:
        screen.delete(0, END)
        screen.insert(0, current_text[0:pos-1])


def on_toggle_angle():
    global angle_mode
    if angle_mode is None:
        angle_mode = True
        angle_btn['text'] = "Deg"
    else:
        angle_mode = None
        angle_btn['text'] = "Rad"


def on_ln():
    try:
        result = float(screen.get())
        result = math.log(result)
        screen.delete(0, END)
        screen.insert(0, str(result))
    except Exception:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


def on_mod():
    pos = len(screen.get())
    screen.insert(pos, '%')


def on_equal(*args):
    try:
        result = screen.get()
        result = eval(result)
        screen.delete(0, END)
        screen.insert(0, result)

    except:
        tkinter.messagebox.showerror("Value Error", "Check your values and operators")


# main entry field for showing expressions and results


screen = Entry(
    calc_win,
    font="Verdana 20",
    fg="black",
    bg="#abbab1",
    bd=0,
    justify=RIGHT,
    insertbackground="#abbab1",
    cursor="arrow"
)
screen.bind("<Return>", on_equal)
screen.bind("<Escape>", on_clear)
screen.bind("<Key-1>", clear_zero_prefix)
screen.bind("<Key-2>", clear_zero_prefix)
screen.bind("<Key-3>", clear_zero_prefix)
screen.bind("<Key-4>", clear_zero_prefix)
screen.bind("<Key-5>", clear_zero_prefix)
screen.bind("<Key-6>", clear_zero_prefix)
screen.bind("<Key-7>", clear_zero_prefix)
screen.bind("<Key-8>", clear_zero_prefix)
screen.bind("<Key-9>", clear_zero_prefix)
screen.bind("<Key-0>", clear_zero_prefix)
screen.bind("<Key-.>", clear_zero_prefix)
screen.insert(0, '0')
screen.focus_set()
screen.pack(expand=TRUE, fill=BOTH)

# first row: trig, factorial and 1-3 with plus operator

row1_frame = Frame(calc_win, bg="#000000")
row1_frame.pack(expand=TRUE, fill=BOTH)

pi_button = Button(row1_frame, text="π", font="Segoe 18", relief=GROOVE, bd=0, command=on_pi, fg="white", bg="#333333")
pi_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

fact_button = Button(row1_frame, text=" x! ", font="Segoe 18", relief=GROOVE, bd=0, command=on_factorial, fg="white", bg="#333333")
fact_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

sin_button = Button(row1_frame, text="sin", font="Segoe 18", relief=GROOVE, bd=0, command=on_sin, fg="white", bg="#333333")
sin_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

cos_button = Button(row1_frame, text="cos", font="Segoe 18", relief=GROOVE, bd=0, command=on_cos, fg="white", bg="#333333")
cos_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

tan_button = Button(row1_frame, text="tan", font="Segoe 18", relief=GROOVE, bd=0, command=on_tan, fg="white", bg="#333333")
tan_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_1 = Button(row1_frame, text="1", font="Segoe 23", relief=GROOVE, bd=0, command=on_num1, fg="white", bg="#333333")
btn_1.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_2 = Button(row1_frame, text="2", font="Segoe 23", relief=GROOVE, bd=0,  command=on_num2, fg="white", bg="#333333")
btn_2.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_3 = Button(row1_frame, text="3", font="Segoe 23", relief=GROOVE, bd=0, command=on_num3, fg="white", bg="#333333")
btn_3.pack(side=LEFT, expand=TRUE, fill=BOTH)

plus_button = Button(row1_frame, text="+", font="Segoe 23", relief=GROOVE, bd=0, command=on_plus, fg="white", bg="#333333")
plus_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

# second row

row2_frame = Frame(calc_win)
row2_frame.pack(expand=TRUE, fill=BOTH)

e_button = Button(row2_frame, text="e", font="Segoe 18", relief=GROOVE, bd=0, command=on_e, fg="white", bg="#333333")
e_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

sqrt_button = Button(row2_frame, text=" √x ", font="Segoe 18", relief=GROOVE, bd=0, command=on_sqrt, fg="white", bg="#333333")
sqrt_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

asin_button = Button(row2_frame, text="sin−1", font="Segoe 11 bold", relief=GROOVE, bd=0, command=on_arcsin, fg="white", bg="#333333")
asin_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

acos_button = Button(row2_frame, text="cos-1", font="Segoe 11 bold", relief=GROOVE, bd=0, command=on_arccos, fg="white", bg="#333333")
acos_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

atan_button = Button(row2_frame, text="tan-1", font="Segoe 11 bold", relief=GROOVE, bd=0, command=on_arctan, fg="white", bg="#333333")
atan_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_4 = Button(row2_frame, text="4", font="Segoe 23", relief=GROOVE, bd=0, command=on_num4, fg="white", bg="#333333")
btn_4.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_5 = Button(row2_frame, text="5", font="Segoe 23", relief=GROOVE, bd=0, command=on_num5, fg="white", bg="#333333")
btn_5.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_6 = Button(row2_frame, text="6", font="Segoe 23", relief=GROOVE, bd=0, command=on_num6, fg="white", bg="#333333")
btn_6.pack(side=LEFT, expand=TRUE, fill=BOTH)

minus_button = Button(row2_frame, text="-", font="Segoe 23", relief=GROOVE, bd=0, command=on_minus, fg="white", bg="#333333")
minus_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

# third row

row3_frame = Frame(calc_win)
row3_frame.pack(expand=TRUE, fill=BOTH)

angle_btn = Button(row3_frame, text="Rad", font="Segoe 12 bold", relief=GROOVE, bd=0, command=on_toggle_angle, fg="white", bg="#333333")
angle_btn.pack(side=LEFT, expand=TRUE, fill=BOTH)

round_button = Button(row3_frame, text="round", font="Segoe 10 bold", relief=GROOVE, bd=0, command=on_round, fg="white", bg="#333333")
round_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

ln_button = Button(row3_frame, text="ln", font="Segoe 18", relief=GROOVE, bd=0, command=on_ln, fg="white", bg="#333333")
ln_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

log_button = Button(row3_frame, text="log", font="Segoe 17", relief=GROOVE, bd=0, command=on_log10, fg="white", bg="#333333")
log_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

power_button = Button(row3_frame, text="x^y", font="Segoe 17", relief=GROOVE, bd=0, command=on_power, fg="white", bg="#333333")
power_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_7 = Button(row3_frame, text="7", font="Segoe 23", relief=GROOVE, bd=0, command=on_num7, fg="white", bg="#333333")
btn_7.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_8 = Button(row3_frame, text="8", font="Segoe 23", relief=GROOVE, bd=0, command=on_num8, fg="white", bg="#333333")
btn_8.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_9 = Button(row3_frame, text="9", font="Segoe 23", relief=GROOVE, bd=0, command=on_num9, fg="white", bg="#333333")
btn_9.pack(side=LEFT, expand=TRUE, fill=BOTH)

multiply_button = Button(row3_frame, text="*", font="Segoe 23", relief=GROOVE, bd=0, command=on_multiply, fg="white", bg="#333333")
multiply_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

# fourth row

row4_frame = Frame(calc_win)
row4_frame.pack(expand=TRUE, fill=BOTH)

mod_button = Button(row4_frame, text="%", font="Segoe 21", relief=GROOVE, bd=0, command=on_mod, fg="white", bg="#333333")
mod_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

open_b_button = Button(row4_frame, text=" ( ", font="Segoe 21", relief=GROOVE, bd=0, command=on_open_bracket, fg="white", bg="#333333")
open_b_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

close_b_button = Button(row4_frame, text=" ) ", font="Segoe 21", relief=GROOVE, bd=0, command=on_close_bracket, fg="white", bg="#333333")
close_b_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

dot_button = Button(row4_frame, text=" • ", font="Segoe 21", relief=GROOVE, bd=0, command=on_dot, fg="white", bg="#333333")
dot_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

clear_button = Button(row4_frame, text="C", font="Segoe 23", relief=GROOVE, bd=0, command=on_clear, fg="white", bg="#333333")
clear_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

backspace_button = Button(row4_frame, text="⌫", font="Segoe 20", relief=GROOVE, bd=0, command=on_backspace, fg="white", bg="#333333")
backspace_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

btn_0 = Button(row4_frame, text="0", font="Segoe 23", relief=GROOVE, bd=0, command=on_num0, fg="white", bg="#333333")
btn_0.pack(side=LEFT, expand=TRUE, fill=BOTH)

equal_button = Button(row4_frame, text="=", font="Segoe 23", relief=GROOVE, bd=0, command=on_equal, fg="white", bg="#333333")
equal_button.pack(side=LEFT, expand=TRUE, fill=BOTH)

divide_button = Button(row4_frame, text="/", font="Segoe 23", relief=GROOVE, bd=0, command=on_divide, fg="white", bg="#333333")
divide_button.pack(side=LEFT, expand=TRUE, fill=BOTH)


calc_win.mainloop()
