# 桌面宠物助手（Desktop Pet Assistant）

## 如何运行
```bash
python3 pet_assistant.py
```

## 你反馈问题的修复说明
1. **200x200 素材显示不全、状态和提示语消失**：
   - 已将宠物区域和窗口高度调大，并固定宠物显示尺寸为 200x200。
   - 提示语区域独立保留，不会被图片“顶掉”。
2. **素材显示成方框，不够圆润**：
   - 对 PNG 素材新增“圆形裁切 + 抗锯齿缩放”显示。
   - 如果系统安装了 Pillow，会自动启用圆形显示（推荐安装）。

## 建议安装依赖（用于圆润显示）
```bash
pip install pillow
```

## 素材准备与命名（必须按此）
把素材放在：`assets/states/`

支持的状态键（文件名）如下：
- `idle`
- `stretch`
- `wag_tail`
- `yawn`
- `walk`
- `run`
- `doze`
- `sleep`
- `play`
- `wool_ball`
- `cat_wand`
- `feed`
- `churu`
- `cat_food`
- `drink`

每个状态可放：
- `<state>.gif`（优先加载）
- `<state>.png`（没有 gif 时加载；支持圆形裁切）

目录示例：
```text
assets/
└── states/
    ├── idle.png
    ├── stretch.gif
    ├── wag_tail.gif
    ├── yawn.png
    └── ...
```

## 交互
- 左键拖动：移动宠物
- 右键菜单：鼓励我一下 / 专注提醒（25分钟）/ 切换状态 / 退出
