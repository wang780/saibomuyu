import random
import textwrap
import tkinter as tk
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageTk
except ImportError:
    Image = ImageDraw = ImageTk = None

APP_DIR = Path(__file__).resolve().parent
ASSETS_DIR = APP_DIR / "assets"
STATES_DIR = ASSETS_DIR / "states"

STATE_CONFIG = {
    "idle": {"label": "发呆", "tips": ["我在你身边安静陪着你。", "先稳住节奏，我们一点点完成。"]},
    "stretch": {"label": "伸懒腰", "tips": ["要不要和我一起伸展一下肩颈？"]},
    "wag_tail": {"label": "摇尾巴", "tips": ["看到你认真工作，我超开心。"]},
    "yawn": {"label": "打哈欠", "tips": ["如果困了，站起来走两分钟会舒服很多。"]},
    "walk": {"label": "走路", "tips": ["我在桌面巡逻中，你继续专注就好。"]},
    "run": {"label": "跑步", "tips": ["冲刺一下，先拿下这个小目标！"]},
    "doze": {"label": "打盹", "tips": ["短暂放松一下，回来会更高效。"]},
    "sleep": {"label": "睡觉", "tips": ["Zzz… 我在安静陪伴。"]},
    "play": {"label": "玩耍", "tips": ["劳逸结合，效率反而更高。"]},
    "wool_ball": {"label": "玩毛球", "tips": ["毛球时间到，快乐+1。"]},
    "cat_wand": {"label": "玩逗猫棒", "tips": ["来互动一下，切换心情。"]},
    "feed": {"label": "喂食", "tips": ["谢谢投喂，我元气恢复啦。"]},
    "churu": {"label": "猫条", "tips": ["猫条真香，幸福值上升。"]},
    "cat_food": {"label": "猫粮", "tips": ["补给完成，继续陪你。"]},
    "drink": {"label": "喝水", "tips": ["我喝水了，你也别忘记补水。"]},
}

DEFAULT_QUOTES = [
    "辛苦啦，先喝一口水再继续吧。",
    "已经很棒了，我们再完成一小步。",
    "慢一点没关系，稳定推进就很好。",
    "给眼睛休息 20 秒，再回来冲刺。",
]


class DesktopPet:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("桌面宠物助手")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)

        self.root.configure(bg="#F6F8FF")
        self.frame = tk.Frame(self.root, bg="#F6F8FF", padx=8, pady=8)
        self.frame.pack()

        self.pet_label = tk.Label(self.frame, bg="#F6F8FF", bd=0)
        self.pet_label.pack()

        self.status_label = tk.Label(self.frame, text="状态：发呆", bg="#F6F8FF", fg="#666", font=("Microsoft YaHei", 9))
        self.status_label.pack(pady=(4, 2))

        self.bubble = tk.Label(
            self.frame,
            text="你好呀，我会一直陪着你办公。",
            bg="#FFFDF2",
            fg="#333",
            font=("Microsoft YaHei", 10),
            padx=10,
            pady=7,
            relief="solid",
            bd=1,
            wraplength=220,
            justify="left",
            anchor="w",
        )
        self.bubble.pack(pady=(2, 0), fill="x")

        self.drag_start = (0, 0)
        self.current_state = "idle"
        self.current_frames = []
        self.current_frame_index = 0
        self.tk_refs = []

        self._set_state("idle")
        self._bind_events()

        self.root.after(5000, self._ambient_message)
        self.root.after(120, self._animate)
        self.root.after(35000, self._auto_state_change)

        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f"300x380+{sw-350}+{sh-470}")

    def _state_asset_candidates(self, state_name: str):
        return [STATES_DIR / f"{state_name}.gif", STATES_DIR / f"{state_name}.png"]

    def _rounded_tk_image(self, img_path: Path):
        if Image is None or ImageTk is None:
            return tk.PhotoImage(file=str(img_path))

        img = Image.open(img_path).convert("RGBA")
        w, h = img.size
        side = min(w, h)
        left = (w - side) // 2
        top = (h - side) // 2
        img = img.crop((left, top, left + side, top + side))

        # 统一缩放到 200，避免挤掉状态和提示语
        img = img.resize((200, 200), Image.Resampling.LANCZOS)

        mask = Image.new("L", (200, 200), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, 199, 199), fill=255)
        img.putalpha(mask)

        tk_img = ImageTk.PhotoImage(img)
        self.tk_refs.append(tk_img)
        return tk_img

    def _load_frames_for_state(self, state_name: str):
        frames = []
        gif_path, png_path = self._state_asset_candidates(state_name)

        # GIF 仍用 Tk 原生逐帧加载；PNG 走圆角处理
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
            frames.append(self._rounded_tk_image(png_path))

        if not frames:
            frames.append(self._placeholder_pet())

        return frames

    def _say(self, text: str):
        self.bubble.config(text=textwrap.fill(text, width=16))

    def _set_state(self, state_name: str):
        self.current_state = state_name
        self.current_frames = self._load_frames_for_state(state_name)
        self.current_frame_index = 0
        self.pet_label.configure(image=self.current_frames[0])

        cfg = STATE_CONFIG.get(state_name, STATE_CONFIG["idle"])
        self.status_label.config(text=f"状态：{cfg['label']}")
        tips = cfg.get("tips") or []
        if tips:
            self._say(random.choice(tips))

    def _placeholder_pet(self):
        img = tk.PhotoImage(width=200, height=200)
        for x in range(0, 200):
            for y in range(0, 200):
                color = "#FFD1DC" if (x - 100) ** 2 + (y - 100) ** 2 < 90**2 else "#F6F8FF"
                img.put(color, (x, y))
        for eye_x in (78, 122):
            for x in range(eye_x - 4, eye_x + 4):
                for y in range(82, 92):
                    img.put("#333333", (x, y))
        for x in range(86, 114):
            img.put("#CC3366", (x, 124))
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
        menu.add_command(label="鼓励我一下", command=lambda: self._say(random.choice(DEFAULT_QUOTES)))
        menu.add_command(label="专注提醒（25分钟）", command=self._focus_reminder)
        menu.add_separator()

        state_menu = tk.Menu(menu, tearoff=0)
        for key, cfg in STATE_CONFIG.items():
            state_menu.add_command(label=cfg["label"], command=lambda s=key: self._set_state(s))
        menu.add_cascade(label="切换陪伴状态", menu=state_menu)
        menu.add_separator()
        menu.add_command(label="退出", command=self.root.destroy)
        menu.tk_popup(event.x_root, event.y_root)

    def _ambient_message(self):
        mood_pool = DEFAULT_QUOTES + STATE_CONFIG.get(self.current_state, {}).get("tips", [])
        self._say(random.choice(mood_pool))
        self.root.after(random.randint(30000, 60000), self._ambient_message)

    def _focus_reminder(self):
        self._say("好的，开始 25 分钟专注。我会在结束时提醒你。")
        self.root.after(25 * 60 * 1000, lambda: self._say("25 分钟到啦，起身活动一下肩颈吧。"))

    def _auto_state_change(self):
        cycle = ["stretch", "wag_tail", "walk", "doze", "idle", "play", "yawn", "run", "sleep"]
        self._set_state(random.choice(cycle))
        self.root.after(35000, self._auto_state_change)

    def _animate(self):
        if len(self.current_frames) > 1:
            self.current_frame_index = (self.current_frame_index + 1) % len(self.current_frames)
            self.pet_label.configure(image=self.current_frames[self.current_frame_index])
        self.root.after(120, self._animate)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    DesktopPet().run()
