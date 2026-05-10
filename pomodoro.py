#!/usr/bin/env python3
"""Desktop Pomodoro timer for macOS. Run: python3 pomodoro.py"""
import subprocess
import tkinter as tk
from tkinter import font

WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 15
ROUNDS_BEFORE_LONG_BREAK = 4

WORK = "work"
SHORT_BREAK = "short_break"
LONG_BREAK = "long_break"

PHASE_LABEL = {
    WORK: "专注中",
    SHORT_BREAK: "短休息",
    LONG_BREAK: "长休息",
}
PHASE_COLOR = {
    WORK: "#e06c75",
    SHORT_BREAK: "#98c379",
    LONG_BREAK: "#61afef",
}
PHASE_MINUTES = {
    WORK: WORK_MIN,
    SHORT_BREAK: SHORT_BREAK_MIN,
    LONG_BREAK: LONG_BREAK_MIN,
}


def notify(title, message):
    subprocess.Popen(
        ["osascript", "-e", f'display notification "{message}" with title "{title}"']
    )
    subprocess.Popen(["afplay", "/System/Library/Sounds/Glass.aiff"])


class Pomodoro:
    def __init__(self, root):
        self.root = root
        self.phase = WORK
        self.completed_pomodoros = 0
        self.round_in_cycle = 0
        self.remaining = PHASE_MINUTES[WORK] * 60
        self.running = False
        self._tick_job = None
        self._build_ui()
        self._render()

    def _build_ui(self):
        self.root.title("番茄钟")
        self.root.geometry("360x420")
        self.root.configure(bg="#282c34")
        self.root.resizable(False, False)

        time_font = font.Font(family="Helvetica Neue", size=72, weight="bold")
        label_font = font.Font(family="Helvetica Neue", size=16)
        button_font = font.Font(family="Helvetica Neue", size=14, weight="bold")
        small_font = font.Font(family="Helvetica Neue", size=12)

        self.phase_label = tk.Label(
            self.root, text="", font=label_font, bg="#282c34", fg="#abb2bf"
        )
        self.phase_label.pack(pady=(36, 8))

        self.time_label = tk.Label(
            self.root, text="", font=time_font, bg="#282c34", fg="#ffffff"
        )
        self.time_label.pack(pady=(0, 24))

        button_frame = tk.Frame(self.root, bg="#282c34")
        button_frame.pack()

        self.start_button = tk.Button(
            button_frame,
            text="开始",
            font=button_font,
            width=8,
            command=self.toggle,
            highlightbackground="#282c34",
        )
        self.start_button.grid(row=0, column=0, padx=6)

        tk.Button(
            button_frame,
            text="跳过",
            font=button_font,
            width=8,
            command=self.skip,
            highlightbackground="#282c34",
        ).grid(row=0, column=1, padx=6)

        tk.Button(
            button_frame,
            text="重置",
            font=button_font,
            width=8,
            command=self.reset,
            highlightbackground="#282c34",
        ).grid(row=0, column=2, padx=6)

        self.count_label = tk.Label(
            self.root, text="", font=small_font, bg="#282c34", fg="#5c6370"
        )
        self.count_label.pack(side="bottom", pady=18)

    def _render(self):
        mins, secs = divmod(self.remaining, 60)
        self.time_label.config(text=f"{mins:02d}:{secs:02d}", fg=PHASE_COLOR[self.phase])
        self.phase_label.config(text=PHASE_LABEL[self.phase])
        self.start_button.config(text="暂停" if self.running else "开始")
        self.count_label.config(
            text=f"今日已完成 {self.completed_pomodoros} 个番茄"
        )

    def toggle(self):
        self.running = not self.running
        if self.running:
            self._schedule_tick()
        else:
            self._cancel_tick()
        self._render()

    def _schedule_tick(self):
        self._tick_job = self.root.after(1000, self._tick)

    def _cancel_tick(self):
        if self._tick_job is not None:
            self.root.after_cancel(self._tick_job)
            self._tick_job = None

    def _tick(self):
        if not self.running:
            return
        self.remaining -= 1
        if self.remaining <= 0:
            self._advance_phase()
        self._render()
        if self.running:
            self._schedule_tick()

    def _advance_phase(self):
        if self.phase == WORK:
            self.completed_pomodoros += 1
            self.round_in_cycle += 1
            if self.round_in_cycle >= ROUNDS_BEFORE_LONG_BREAK:
                self.phase = LONG_BREAK
                self.round_in_cycle = 0
            else:
                self.phase = SHORT_BREAK
            notify("番茄钟", f"完成一个番茄,休息一下({PHASE_LABEL[self.phase]})")
        else:
            self.phase = WORK
            notify("番茄钟", "休息结束,开始下一个番茄")
        self.remaining = PHASE_MINUTES[self.phase] * 60

    def skip(self):
        self._cancel_tick()
        self.running = False
        self.remaining = 0
        self._advance_phase()
        self._render()

    def reset(self):
        self._cancel_tick()
        self.running = False
        self.phase = WORK
        self.round_in_cycle = 0
        self.remaining = PHASE_MINUTES[WORK] * 60
        self._render()


if __name__ == "__main__":
    root = tk.Tk()
    Pomodoro(root)
    root.mainloop()
