import random
import tkinter as tk
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
ASSETS_DIR = APP_DIR / "assets"
STATES_DIR = ASSETS_DIR / "states"
FOOD_DIR = ASSETS_DIR / "food"
TOY_DIR = ASSETS_DIR / "toys"

STATE_CONFIG = {
    "idle": {"label": "发呆", "tips": ["我在陪你专注工作～", "发会儿呆也很治愈。"]},
    "stretch": {"label": "伸懒腰", "tips": ["伸个懒腰，放松一下肩颈～"]},
    "wag_tail": {"label": "摇尾巴", "tips": ["看到你认真工作，我超开心！"]},
    "yawn": {"label": "打哈欠", "tips": ["困了就起来活动 2 分钟吧。"]},
    "walk": {"label": "走路", "tips": ["我在你桌面巡逻中～"]},
    "run": {"label": "跑步", "tips": ["冲刺模式开启，一起加油！"]},
    "doze": {"label": "打盹", "tips": ["小睡一会儿，恢复精力。"]},
    "sleep": {"label": "睡觉", "tips": ["安静陪伴中…Zzz"]},
    "play": {"label": "玩耍", "tips": ["劳逸结合，效率更高。"]},
    "wool_ball": {"label": "玩毛球", "tips": ["毛球最好玩啦！"]},
    "cat_wand": {"label": "玩逗猫棒", "tips": ["快来互动一下吧～"]},
    "feed": {"label": "喂食", "tips": ["谢谢投喂，我超满足～"]},
    "churu": {"label": "猫条", "tips": ["猫条时间！幸福+1"]},
    "cat_food": {"label": "猫粮", "tips": ["猫粮补给完成！"]},
    "drink": {"label": "喝水", "tips": ["我喝水了，你也记得喝水～"]},
}

DEFAULT_QUOTES = [
    "辛苦啦，记得喝水～",
    "专注 25 分钟后休息一下吧。",
    "你已经做得很棒了！",
    "深呼吸，继续前进。",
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

        self.status_label = tk.Label(
            self.frame,
            text="状态：发呆",
            bg="white",
            fg="#666",
            font=("Microsoft YaHei", 9),
        )
        self.status_label.pack()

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

        self.drag_start = (0, 0)
        self.current_state = "idle"
        self.current_frames = []
        self.current_frame_index = 0

        self._set_state("idle")
        self._bind_events()

        self.root.after(2000, self._random_message)
        self.root.after(100, self._animate)
        self.root.after(35_000, self._auto_state_change)

        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"260x300+{sw-300}+{sh-400}")

    def _state_asset_candidates(self, state_name: str):
        return [
            STATES_DIR / f"{state_name}.gif",
            STATES_DIR / f"{state_name}.png",
        ]

    def _load_frames_for_state(self, state_name: str):
        frames = []
        gif_path, png_path = self._state_asset_candidates(state_name)
        if gif_path.exists():
            index = 0
            while True:
                try:
                    frame = tk.PhotoImage(file=str(gif_path), format=f"gif -index {index}")
                    frames.append(frame)
                    index += 1
                except tk.TclError:
                    break

        if not frames and png_path.exists():
            frames.append(tk.PhotoImage(file=str(png_path)))

        if not frames:
            frames.append(self._placeholder_pet())
        return frames

    def _set_state(self, state_name: str):
        self.current_state = state_name
        self.current_frames = self._load_frames_for_state(state_name)
        self.current_frame_index = 0
        self.pet_label.configure(image=self.current_frames[0])

        cfg = STATE_CONFIG.get(state_name, STATE_CONFIG["idle"])
        self.status_label.config(text=f"状态：{cfg['label']}")
        if cfg["tips"]:
            self.bubble.config(text=random.choice(cfg["tips"]))

    def _placeholder_pet(self):
        img = tk.PhotoImage(width=200, height=180)
        for x in range(20, 180):
            for y in range(20, 160):
                color = "#FFD1DC" if (x - 100) ** 2 + (y - 90) ** 2 < 62**2 else "white"
                img.put(color, (x, y))
        for eye_x in (80, 120):
            for x in range(eye_x - 4, eye_x + 4):
                for y in range(75, 85):
                    img.put("#333333", (x, y))
        for x in range(86, 114):
            img.put("#CC3366", (x, 112))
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

        state_menu = tk.Menu(menu, tearoff=0)
        for state_key, cfg in STATE_CONFIG.items():
            state_menu.add_command(label=cfg["label"], command=lambda s=state_key: self._set_state(s))
        menu.add_cascade(label="切换陪伴状态", menu=state_menu)

        feed_menu = tk.Menu(menu, tearoff=0)
        feed_menu.add_command(label="喂食", command=lambda: self._set_state("feed"))
        feed_menu.add_command(label="猫条", command=lambda: self._set_state("churu"))
        feed_menu.add_command(label="猫粮", command=lambda: self._set_state("cat_food"))
        feed_menu.add_command(label="喝水", command=lambda: self._set_state("drink"))
        menu.add_cascade(label="投喂互动", menu=feed_menu)

        play_menu = tk.Menu(menu, tearoff=0)
        play_menu.add_command(label="玩耍", command=lambda: self._set_state("play"))
        play_menu.add_command(label="玩毛球", command=lambda: self._set_state("wool_ball"))
        play_menu.add_command(label="玩逗猫棒", command=lambda: self._set_state("cat_wand"))
        menu.add_cascade(label="玩具互动", menu=play_menu)

        menu.add_separator()
        menu.add_command(label="退出", command=self.root.destroy)
        menu.tk_popup(event.x_root, event.y_root)

    def _random_message(self):
        self.bubble.config(text=random.choice(DEFAULT_QUOTES))
        self.root.after(45_000, self._random_message)

    def _focus_reminder(self):
        self.bubble.config(text="已开始 25 分钟专注计时，冲鸭！")
        self.root.after(25 * 60 * 1000, lambda: self.bubble.config(text="25分钟到啦，起来活动一下～"))

    def _auto_state_change(self):
        cycle = ["stretch", "wag_tail", "walk", "doze", "idle", "play", "yawn", "run"]
        self._set_state(random.choice(cycle))
        self.root.after(35_000, self._auto_state_change)

    def _animate(self):
        if len(self.current_frames) > 1:
            self.current_frame_index = (self.current_frame_index + 1) % len(self.current_frames)
            self.pet_label.configure(image=self.current_frames[self.current_frame_index])
        self.root.after(120, self._animate)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    DesktopPet().run()
