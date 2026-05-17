# 桌面宠物助手（Desktop Pet Assistant）

## 如何运行
```bash
python3 pet_assistant.py
```

## assets 素材目录（已独立）
请将所有素材都放进独立的 `assets/` 目录：

```text
assets/
├── states/                      # 宠物陪伴状态素材
│   ├── idle.gif|png             # 发呆
│   ├── stretch.gif|png          # 伸懒腰
│   ├── wag_tail.gif|png         # 摇尾巴
│   ├── yawn.gif|png             # 打哈欠
│   ├── walk.gif|png             # 走路
│   ├── run.gif|png              # 跑步
│   ├── doze.gif|png             # 打盹
│   ├── sleep.gif|png            # 睡觉
│   ├── play.gif|png             # 玩耍
│   ├── wool_ball.gif|png        # 玩毛球
│   └── cat_wand.gif|png         # 玩逗猫棒
├── food/                        # 喂食素材（可选扩展）
│   ├── feed.png                 # 喂食
│   ├── churu.png                # 猫条
│   ├── cat_food.png             # 猫粮
│   └── drink.png                # 喝水
└── toys/                        # 玩具素材（可选扩展）
    ├── wool_ball.png
    └── cat_wand.png
```

> 当前程序状态图实际读取 `assets/states/<state>.gif|png`。`food/` 与 `toys/` 目录已预留，便于你后续叠加道具图层。

## 已支持的陪伴状态
- 伸懒腰（`stretch`）
- 摇尾巴（`wag_tail`）
- 打哈欠（`yawn`）
- 走路（`walk`）
- 跑步（`run`）
- 打盹（`doze`）
- 发呆（`idle`）
- 睡觉（`sleep`）
- 玩耍状态（`play`）
- 玩毛球（`wool_ball`）
- 玩逗猫棒（`cat_wand`）
- 喂食状态（`feed`）
- 猫条（`churu`）
- 猫粮（`cat_food`）
- 喝水（`drink`）

## 交互
- 左键拖动：移动宠物
- 右键菜单：
  - 切换陪伴状态（完整状态列表）
  - 投喂互动（喂食、猫条、猫粮、喝水）
  - 玩具互动（玩耍、毛球、逗猫棒）
  - 专注提醒（25分钟）

## 说明
- 每 35 秒会自动切换一次陪伴状态。
- 如果某状态缺少素材，会自动回退到内置占位图，不会崩溃。
