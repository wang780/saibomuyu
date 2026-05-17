# 桌面宠物助手（Desktop Pet Assistant）

## 如何运行
```bash
python3 pet_assistant.py
```

## 你需要准备的素材（必看）
请把素材统一放在独立目录 `assets/` 下：

```text
assets/
└── states/
    ├── idle.gif|png
    ├── stretch.gif|png
    ├── wag_tail.gif|png
    ├── yawn.gif|png
    ├── walk.gif|png
    ├── run.gif|png
    ├── doze.gif|png
    ├── sleep.gif|png
    ├── play.gif|png
    ├── wool_ball.gif|png
    ├── cat_wand.gif|png
    ├── feed.gif|png
    ├── churu.gif|png
    ├── cat_food.gif|png
    └── drink.gif|png
```

### 命名规则
- 文件名必须和下面“状态键”一致（全小写，下划线分隔）。
- 每个状态支持两种格式：`<状态键>.gif` 或 `<状态键>.png`。
- 同时存在时，程序优先加载 GIF。

| 展示名称 | 状态键（文件名） |
|---|---|
| 发呆 | `idle` |
| 伸懒腰 | `stretch` |
| 摇尾巴 | `wag_tail` |
| 打哈欠 | `yawn` |
| 走路 | `walk` |
| 跑步 | `run` |
| 打盹 | `doze` |
| 睡觉 | `sleep` |
| 玩耍 | `play` |
| 玩毛球 | `wool_ball` |
| 玩逗猫棒 | `cat_wand` |
| 喂食 | `feed` |
| 猫条 | `churu` |
| 猫粮 | `cat_food` |
| 喝水 | `drink` |

### 素材建议
- 推荐尺寸：`160x160` 到 `300x300`。
- 推荐透明背景（PNG/GIF）。
- GIF 帧数和尺寸过大时，CPU 占用会上升。

## 提示语展示优化（本次改进）
- 气泡文案改为更口语、自然的节奏，减少“命令感”。
- 文案自动换行（固定宽度），避免一整行过长影响观感。
- 随机提示间隔改为 30–60 秒浮动，更接近自然陪伴节奏。
- 状态切换时优先显示该状态的语义提示语。

## 交互
- 左键拖动：移动宠物。
- 右键菜单：
  - 鼓励我一下
  - 专注提醒（25分钟）
  - 切换陪伴状态（全部状态）
  - 退出
