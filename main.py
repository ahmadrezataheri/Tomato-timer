from tkinter import *
import math

YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
work_min = 25
long_break_min = 20
short_break_min = 5
reps = 0
timer = None  




def start_timer():
    global reps
    reps += 1
    work_sec = work_min * 60
    long_break_sec = long_break_min * 60
    short_break_sec = short_break_min * 60

    if reps % 8 == 0:
        count_down(long_break_sec)
        name_label.config(text="Long Break", fg="red")
    elif reps % 2 == 0:
        count_down(short_break_sec)
        name_label.config(text="Short Break", fg="blue")
    else:
        count_down(work_sec)
        name_label.config(text="Work", fg="green")


def count_down(count):
    global timer
    count_min = math.floor(count / 60)
    count_sec = count % 60

    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")

    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()   


def reset_timer():
    global reps, timer
    reps = 0
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    name_label.config(text="Timer")
    done_label.config(text="DONE")


window = Tk()
window.title("Pomodoro")
window.config(bg=YELLOW, padx=50, pady=50)

canvas = Canvas(width=700, height=600, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(350, 300, image=tomato_img)
timer_text = canvas.create_text(350, 300, text="00:00", fill="white", font=(FONT_NAME, 45, "bold"))
canvas.grid(column=2, row=2)

name_label = Label(text="Timer", font=(FONT_NAME, 30, "bold"), bg=YELLOW)
name_label.grid(column=2, row=1)

done_label = Label(text="DONE", font=(FONT_NAME, 12), bg=YELLOW, fg="green")
done_label.grid(column=2, row=3)

BTN_BG = "#6C63FF"
BTN_ACTIVE = "#5848D6"
BTN_FG = "white"

start_button = Button(text="Start", font=(FONT_NAME, 16, "bold"),
                      bg=BTN_BG, fg=BTN_FG,
                      activebackground=BTN_ACTIVE,
                      relief="flat", padx=20, pady=10, command=start_timer)
start_button.grid(column=1, row=3, padx=20)

reset_button = Button(text="Reset", font=(FONT_NAME, 16, "bold"),
                      bg="#FF6B6B", fg="white",
                      activebackground="#D95353",
                      relief="flat", padx=20, pady=10,
                      command=reset_timer)
reset_button.grid(column=3, row=3, padx=20)

window.mainloop()
