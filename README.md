# codex-calculator

这个仓库现在包含两种计算器：

- **Web 版计算器（主要交付）**：`index.html`
- **命令行版计算器（保留）**：`calculator.py`

## 在 GitHub Codespaces 里预览 Web 计算器

最短命令（在仓库根目录执行）：

```bash
python3 -m http.server 8000
```

然后在 Codespaces 的 **Ports** 面板打开 `8000` 端口（Open in Browser），即可看到可点击计算器界面。

## Web 版功能

- 按钮：`0-9`、`.`、`+ - × ÷`、`=`、`C`、`⌫`
- 支持鼠标点击
- 支持键盘输入：
  - 数字与 `.`
  - 运算符 `+ - * /`
  - `Enter` 或 `=` 执行计算
  - `Backspace` 删除一位
  - `Esc` 或 `c` 清空
- 除以 0 时显示 `Error`

## 命令行版用法（可选）
一个简单的命令行计算器，支持加减乘除。

## 用法

```bash
python3 calculator.py add 3 5
python3 calculator.py sub 9 4
python3 calculator.py mul 2 8
python3 calculator.py div 10 2
```

## 支持的操作

- `add`: 加法
- `sub`: 减法
- `mul`: 乘法
- `div`: 除法（除数不能为 0）
