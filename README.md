# NeverEnd - 电脑防休眠工具

一个简单的 Windows 桌面应用，用于防止电脑自动休眠或锁定屏幕。

## 功能特点

- 🚀 **简单易用**：点击即可开始/停止防休眠
- ⚡ **两种模式**：
  - **系统 API 模式**（推荐）：调用 Windows 系统 API，更可靠，不影响你的正常操作
  - **模拟按键模式**：定期发送无害的按键信号，保持系统活跃
- ⏱️ **可调间隔**：自定义防休眠的检查间隔时间
- 🎨 **简洁界面**：基于 Tkinter 的干净用户界面

## 快速开始

### 方式 1：直接运行（需 Python）

```bash
python neverend.py
```

### 方式 2：使用预打包 exe（推荐）

1. 前往 [Releases](https://github.com/你的用户名/NeverEnd/releases) 下载 `NeverEnd.exe`
2. 双击运行，无需安装 Python

## 从源码打包 exe

```bash
# 安装依赖
pip install pyinstaller

# 方式 A：使用构建脚本（推荐）
build.bat        # 或 PowerShell: .\build.ps1

# 方式 B：手动打包
pyinstaller --noconfirm neverend.spec
```

打包完成后，exe 位于 `dist/NeverEnd.exe`。

若需自定义图标，将 `neverend.ico` 放在项目根目录，并修改 `neverend.spec` 中 EXE 的 `icon='neverend.ico'` 参数。

## 使用说明

1. 启动程序后，选择防休眠方法：
   - **系统 API**（推荐）：使用 Windows 原生 API 防止休眠
   - **模拟按键**：发送虚拟按键信号
2. 设置间隔时间（秒数）
3. 点击 **「开始」** 启动防休眠
4. 需要停止时，点击 **「停止」** 或关闭程序

## 技术说明

- **系统 API 模式**：使用 Windows `SetThreadExecutionState` API，保持系统运行状态
- **模拟按键模式**：定期发送 Scroll Lock 键的虚拟事件，保持系统活跃

## 系统要求

- Windows 10/11
- 源码运行：Python 3.6+（Tkinter 随 Python 安装）

## 上传到 GitHub

1. 初始化仓库并提交代码：
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/你的用户名/NeverEnd.git
   git push -u origin main
   ```

2. 发布 Release 并附带 exe：
   - 在 GitHub 仓库点击 **Releases** → **Create a new release**
   - 填写版本号（如 `v1.0.0`）和说明
   - 将 `dist/NeverEnd.exe` 拖入 **Attach binaries** 后发布

## 许可证

MIT License
