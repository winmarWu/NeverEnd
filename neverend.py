#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NeverEnd - 电脑防休眠工具
点击"开始"按钮后，程序会防止电脑休眠或锁定屏幕。
支持系统 API 和模拟按键两种模式。
"""

import sys
import os
import tkinter as tk
from tkinter import ttk
import threading
import time
import ctypes

# 仅支持 Windows
if sys.platform != "win32":
    sys.exit("NeverEnd 仅支持 Windows 系统。")

# Windows API 防止休眠
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002

try:
    ctypes.windll.kernel32.SetThreadExecutionState.argtypes = (ctypes.c_uint32,)
    ctypes.windll.kernel32.SetThreadExecutionState.restype = ctypes.c_uint32
except (AttributeError, OSError):
    pass


def _get_resource_path(relative_path: str) -> str:
    """获取资源文件绝对路径，兼容 PyInstaller 打包后的运行环境。"""
    if getattr(sys, "frozen", False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


class NeverEndApp:
    def __init__(self, root):
        self.root = root
        self.root.title("NeverEnd - 电脑防休眠工具")
        self.root.geometry("360x340")
        self.root.resizable(True, False)
        self.running = False
        self.thread = None

        # 设置窗口图标（可选，文件存在时生效）
        icon_path = _get_resource_path("neverend.ico")
        if os.path.isfile(icon_path):
            try:
                self.root.iconbitmap(icon_path)
            except tk.TclError:
                pass

        # 创建界面
        self.setup_ui()

    def setup_ui(self):
        # 主标题
        title_label = tk.Label(
            self.root,
            text="⚡ NeverEnd",
            font=("Arial", 16, "bold"),
            fg="#333"
        )
        title_label.pack(pady=15)

        # 状态标签
        self.status_label = tk.Label(
            self.root,
            text="状态: 已停止",
            font=("Arial", 12),
            fg="#666"
        )
        self.status_label.pack(pady=8)

        # 间隔时间设置
        interval_frame = tk.Frame(self.root)
        interval_frame.pack(pady=6)

        tk.Label(
            interval_frame,
            text="间隔时间(秒):",
            font=("Arial", 10)
        ).pack(side=tk.LEFT, padx=5)

        self.interval_var = tk.StringVar(value="60")
        interval_entry = tk.Entry(
            interval_frame,
            textvariable=self.interval_var,
            width=8,
            font=("Arial", 10)
        )
        interval_entry.pack(side=tk.LEFT)

        # 方法选择
        method_frame = tk.Frame(self.root)
        method_frame.pack(pady=6)

        self.method_var = tk.StringVar(value="system")
        tk.Radiobutton(
            method_frame,
            text="系统API (推荐)",
            variable=self.method_var,
            value="system",
            font=("Arial", 9)
        ).pack(anchor=tk.W)

        tk.Radiobutton(
            method_frame,
            text="模拟按键",
            variable=self.method_var,
            value="keypress",
            font=("Arial", 9)
        ).pack(anchor=tk.W)

        # 开始/停止按钮
        self.button = tk.Button(
            self.root,
            text="开始",
            command=self.toggle,
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            width=15,
            height=2,
            relief=tk.FLAT,
            cursor="hand2"
        )
        self.button.pack(pady=12)

        # 说明标签
        info_label = tk.Label(
            self.root,
            text="系统API方法更可靠，不影响操作",
            font=("Arial", 8),
            fg="#999"
        )
        info_label.pack(pady=8)

    def prevent_sleep_system(self):
        """使用系统API防止休眠"""
        try:
            ctypes.windll.kernel32.SetThreadExecutionState(
                ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
            )
            return True
        except (AttributeError, OSError):
            return False

    def prevent_sleep_keypress(self):
        """通过模拟按键防止休眠"""
        try:
            VK_SCROLL = 0x91
            KEYEVENTF_KEYUP = 0x0002
            ctypes.windll.user32.keybd_event(VK_SCROLL, 0, 0, 0)
            time.sleep(0.01)
            ctypes.windll.user32.keybd_event(VK_SCROLL, 0, KEYEVENTF_KEYUP, 0)
            return True
        except (AttributeError, OSError):
            return False

    def run_prevention(self):
        """后台运行防休眠任务"""
        method = self.method_var.get()

        if method == "system":
            # 系统API方法：一次设置即可
            self.prevent_sleep_system()
            while self.running:
                time.sleep(1)
            # 停止时恢复正常休眠
            try:
                ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
            except (AttributeError, OSError):
                pass

        else:  # keypress
            # 按键方法：需要定期发送
            while self.running:
                try:
                    interval = int(self.interval_var.get())
                    if interval < 1:
                        interval = 1
                except (ValueError, tk.TclError):
                    interval = 60

                self.prevent_sleep_keypress()
                time.sleep(interval)

    def toggle(self):
        """切换开始/停止状态"""
        if self.running:
            # 停止
            self.running = False
            self.button.config(text="开始", bg="#4CAF50")
            self.status_label.config(text="状态: 已停止", fg="#666")
        else:
            # 开始
            try:
                interval = int(self.interval_var.get())
                if interval < 1:
                    self.interval_var.set("60")
            except (ValueError, tk.TclError):
                self.interval_var.set("60")

            self.running = True
            self.button.config(text="停止", bg="#f44336")
            self.status_label.config(text="状态: 运行中", fg="#4CAF50")

            # 启动后台线程
            self.thread = threading.Thread(target=self.run_prevention, daemon=True)
            self.thread.start()

    def on_close(self):
        """窗口关闭时的处理"""
        self.running = False
        try:
            ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
        except (AttributeError, OSError):
            pass
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = NeverEndApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()