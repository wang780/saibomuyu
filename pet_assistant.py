import random
import tkinter as tk
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
ASSETS_DIR = APP_DIR / "assets"

DEFAULT_QUOTES = [
    "辛苦啦，记得喝水～",
    "专注 25 分钟后休息一下吧。",
    "你已经做得很棒了！",
    "深呼吸，继续前进。",
    "完成一个小目标，就离大目标更近一步。",
]


class DesktopPet:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("桌面宠物助手")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)

        try:
            self.root.wm_attributes("-transparentcolor", "white")
        except tk.TclError:
            pass

        self.root.configure(bg="white")
        self.frame = tk.Frame(self.root, bg="white")
        self.frame.pack()

        self.pet_label = tk.Label(self.frame, bg="white", bd=0)
        self.pet_label.pack()

        self.bubble = tk.Label(
            self.frame,
            text="你好，我来陪你办公！",
            bg="#FFF8DC",
            fg="#333",
            font=("Microsoft YaHei", 10),
            padx=8,
            pady=6,
            relief="solid",
            bd=1,
        )
        self.bubble.pack(pady=6)

        self.frames = []
        self.current_frame = 0
        self.drag_start = (0, 0)

        self._load_pet_asset()
        self._bind_events()

        self.root.after(2000, self._random_message)
        self.root.after(100, self._animate)

        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"220x260+{sw-260}+{sh-360}")

    def _load_pet_asset(self):
        """优先加载 assets/pet.gif；否则使用内置占位图。"""
        gif_path = ASSETS_DIR / "pet.gif"
        png_path = ASSETS_DIR / "pet.png"

        if gif_path.exists():
            index = 0
            while True:
                try:
                    frame = tk.PhotoImage(file=str(gif_path), format=f"gif -index {index}")
                    self.frames.append(frame)
                    index += 1
                except tk.TclError:
                    break

        if not self.frames and png_path.exists():
            self.frames.append(tk.PhotoImage(file=str(png_path)))

        if not self.frames:
            self.frames.append(self._placeholder_pet())

        self.pet_label.configure(image=self.frames[0])

    def _placeholder_pet(self):
        img = tk.PhotoImage(width=180, height=180)
        # 简单像素图占位
        for x in range(20, 160):
            for y in range(20, 160):
                color = "#FFD1DC" if (x - 90) ** 2 + (y - 90) ** 2 < 60**2 else "white"
                img.put(color, (x, y))

        for eye_x in (70, 110):
            for x in range(eye_x - 5, eye_x + 5):
                for y in range(78, 88):
                    img.put("#333333", (x, y))
        for x in range(76, 104):
            img.put("#CC3366", (x, 115))

        return img

    def _bind_events(self):
        self.pet_label.bind("<ButtonPress-1>", self._on_drag_start)
        self.pet_label.bind("<B1-Motion>", self._on_drag)
        self.pet_label.bind("<Button-3>", self._show_menu)

    def _on_drag_start(self, event):
        self.drag_start = (event.x, event.y)

    def _on_drag(self, event):
        x = self.root.winfo_x() + event.x - self.drag_start[0]
        y = self.root.winfo_y() + event.y - self.drag_start[1]
        self.root.geometry(f"+{x}+{y}")

    def _show_menu(self, event):
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="鼓励我一下", command=self._random_message)
        menu.add_command(label="专注提醒（25分钟）", command=self._focus_reminder)
        menu.add_separator()
        menu.add_command(label="退出", command=self.root.destroy)
        menu.tk_popup(event.x_root, event.y_root)

    def _random_message(self):
        self.bubble.config(text=random.choice(DEFAULT_QUOTES))
        self.root.after(45_000, self._random_message)

    def _focus_reminder(self):
        self.bubble.config(text="已开始 25 分钟专注计时，冲鸭！")
        self.root.after(25 * 60 * 1000, lambda: self.bubble.config(text="25分钟到啦，起来活动一下～"))

    def _animate(self):
        if len(self.frames) > 1:
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.pet_label.configure(image=self.frames[self.current_frame])
        self.root.after(120, self._animate)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    DesktopPet().run()
