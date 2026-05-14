from tkinter import Tk, StringVar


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
        self.update_count(self.max_seconds)

    def count_down(self):
        if self.count > 0:
            self.update_count(self.count - 1)
            if self.timer is not None:
                self.window.after_cancel(self.timer)
            self.timer = self.window.after(1000, self.count_down)

    def start_count_down(self):
        self.display_count.set(str(self.count))
        if self.timer is not None:
            self.window.after_cancel(self.timer)
        self.timer = self.window.after(1000, self.count_down)
