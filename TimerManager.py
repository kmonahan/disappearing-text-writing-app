from tkinter import Tk, StringVar
from pubsub import pub


class TimerManager:
    def __init__(self, window: Tk, max_seconds=10):
        self.max_seconds = max_seconds
        self.window = window
        self.count = max_seconds
        self.timer: str | None = None
        self.display_count = StringVar()
        self.display_count.set(str(self.count))

    def update_count(self, count: int):
        self.count = count
        self.display_count.set(str(count))

    def reset(self):
        if self.timer is not None:
            self.window.after_cancel(self.timer)
        if self.count <= self.max_seconds / 2:
            pub.sendMessage('timer_reset')
        self.update_count(self.max_seconds)

    def count_down(self):
        if self.count > 0:
            self.update_count(self.count - 1)
            if self.count <= self.max_seconds / 2:
                pub.sendMessage('timer_half')
            if self.timer is not None:
                self.window.after_cancel(self.timer)
            self.timer = self.window.after(1000, self.count_down)
        else:
            pub.sendMessage('timer_zero')

    def start_count_down(self):
        self.display_count.set(str(self.count))
        if self.timer is not None:
            self.window.after_cancel(self.timer)
        self.timer = self.window.after(1000, self.count_down)
