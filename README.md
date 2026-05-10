# 番茄钟 (CC-Pomodoro-Timer)

一个简洁的番茄工作法计时器，提供 **macOS 桌面版**（Python + Tkinter）和 **网页版**（纯 HTML/JS，零依赖）两种实现。

## 功能

- 25 分钟专注 / 5 分钟短休息 / 15 分钟长休息
- 每完成 4 个番茄自动进入长休息
- 阶段切换时系统通知 + 提示音
- 开始 / 暂停 / 跳过 / 重置
- 显示当日已完成番茄数

## 文件说明

| 文件 | 用途 |
|---|---|
| `pomodoro.py` | 桌面版主程序（Tkinter GUI，调用 `osascript` 发通知、`afplay` 播放提示音） |
| `pomodoro.html` | 网页版，双击用浏览器打开即可，按空格可开始/暂停 |
| `启动番茄钟.command` | macOS 双击启动桌面版的快捷脚本 |

## 使用方式

### 桌面版（macOS）
直接双击 `启动番茄钟.command`，或在终端运行：

```bash
python3 pomodoro.py
```

依赖：macOS 自带的 Python 3 + Tkinter，无需额外安装任何包。

### 网页版
双击 `pomodoro.html` 用浏览器打开即可。首次开始时浏览器会请求通知权限，允许后切到其它标签页也能收到提醒。

快捷键：`Space` 开始 / 暂停。

## 自定义时长

修改 `pomodoro.py` 顶部或 `pomodoro.html` 中 `PHASES` 对象里的常量即可：

```python
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 15
ROUNDS_BEFORE_LONG_BREAK = 4
```
