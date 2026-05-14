from tkinter import *

from pubsub import pub

from TimerManager import TimerManager

FONT_NAME = "Courier New"
MAX_SECONDS = 10

window = Tk()
window.config(padx=50, pady=50)
window.title("Disappearing Text Writing App")

timer = TimerManager(window, MAX_SECONDS)

title = Label(text="Write or Else!", font=(FONT_NAME, 48, ""))
title.grid(column=1, row=0)

instructions = Label(text=f"If you stop for more than {MAX_SECONDS} seconds, your words will disappear...", font=(FONT_NAME, 14, ""))
instructions.grid(column=1, row=1)

timer_label = Label(textvariable=timer.display_count, font=(FONT_NAME, 18, ""))
timer_label.grid(column=1, row=3)

entry_field = Text(width=72, height=18, font=(FONT_NAME, 16, "normal"))
entry_field.grid(column=1, row=2)
entry_field.bind('<KeyPress>', lambda _event: timer.reset())
entry_field.bind('<KeyRelease>', lambda _event: timer.start_count_down())

def handle_zero():
    entry_field.delete(1.0, END)

def handle_half_time_remaining():
    timer_label.config(foreground="red", font=(FONT_NAME, 20, "bold"))

def handle_reset():
    timer_label.config(foreground="black", font=(FONT_NAME, 18, ""))

pub.subscribe(handle_zero, 'timer_zero')
pub.subscribe(handle_half_time_remaining, 'timer_half')
pub.subscribe(handle_reset, 'timer_reset')

window.mainloop()