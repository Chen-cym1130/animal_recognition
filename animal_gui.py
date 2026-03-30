"""
动物识别系统 - 基于百度AI
学号：请替换
姓名：请替换
"""

from aip import AipImageClassify
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import os
from datetime import datetime

# ==================== 配置区域 ====================
# 百度AI的钥匙（填你自己的）
APP_ID = '122587880'
API_KEY = 'BUrZ8xIBAQp1c5Kpsagumq14'
SECRET_KEY = 'X4gHVjBZIUQqUYlmisuQzP6kmYcR4L7G'

# 学号和姓名（改成你自己的！！！）
STUDENT_ID = "202335020510"  # ← 改成你的学号
STUDENT_NAME = "陈彦名"  # ← 改成你的姓名
# =================================================

# 创建百度AI客户端
client = AipImageClassify(APP_ID, API_KEY, SECRET_KEY)


class AnimalRecognitionApp:
    """动物识别GUI应用程序"""

    def __init__(self, root):
        self.root = root
        self.root.title("动物识别系统 - 百度AI")
        self.root.geometry("650x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")

        # 创建界面
        self._create_header()  # 头部（显示学号姓名）
        self._create_input_area()  # 输入区域
        self._create_result_area()  # 结果显示区域
        self._create_status_bar()  # 状态栏

    def _create_header(self):
        """创建头部，显示学号和姓名（作业要求）"""
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=100)
        header_frame.pack(fill="x")

        # 标题
        title = tk.Label(header_frame, text="🐾 动物识别系统 🐾",
                         font=("微软雅黑", 18, "bold"),
                         fg="white", bg="#2c3e50")
        title.pack(pady=(15, 5))

        # 学号和姓名（重点：作业要求显示）
        info_text = f"学号：{STUDENT_ID}   姓名：{STUDENT_NAME}"
        info_label = tk.Label(header_frame, text=info_text,
                              font=("微软雅黑", 12),
                              fg="#ecf0f1", bg="#2c3e50")
        info_label.pack(pady=(0, 15))

        # 分隔线
        tk.Frame(self.root, height=2, bg="#3498db").pack(fill="x")

    def _create_input_area(self):
        """创建输入区域"""
        input_frame = tk.Frame(self.root, bg="#f0f0f0", pady=15)
        input_frame.pack(fill="x", padx=20)

        # 路径输入框
        tk.Label(input_frame, text="图片路径：", font=("微软雅黑", 11),
                 bg="#f0f0f0").pack(side="left")

        self.path_entry = tk.Entry(input_frame, width=45, font=("微软雅黑", 10))
        self.path_entry.pack(side="left", padx=10)

        # 浏览按钮
        browse_btn = tk.Button(input_frame, text="📁 浏览",
                               command=self._browse_file,
                               bg="#3498db", fg="white",
                               font=("微软雅黑", 10), padx=10)
        browse_btn.pack(side="left", padx=5)

        # 识别按钮
        self.recognize_btn = tk.Button(input_frame, text="🔍 开始识别",
                                       command=self._recognize,
                                       bg="#27ae60", fg="white",
                                       font=("微软雅黑", 10, "bold"), padx=15)
        self.recognize_btn.pack(side="left", padx=20)

    def _create_result_area(self):
        """创建结果显示区域"""
        result_frame = tk.Frame(self.root, bg="#f8f9fa", pady=10)
        result_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # 结果标题
        tk.Label(result_frame, text="📊 识别结果：", font=("微软雅黑", 11, "bold"),
                 bg="#f8f9fa").pack(anchor="w")

        # 滚动文本框
        self.result_text = scrolledtext.ScrolledText(result_frame,
                                                     width=70, height=18,
                                                     font=("微软雅黑", 10),
                                                     wrap=tk.WORD)
        self.result_text.pack(fill="both", expand=True, pady=5)

    def _create_status_bar(self):
        """创建状态栏"""
        self.status_label = tk.Label(self.root, text="✅ 就绪",
                                     bd=1, relief="sunken", anchor="w",
                                     font=("微软雅黑", 9), bg="#f1f3f4")
        self.status_label.pack(side="bottom", fill="x")

    def _browse_file(self):
        """浏览图片文件"""
        filename = filedialog.askopenfilename(
            title="选择动物图片",
            filetypes=[
                ("图片文件", "*.jpg *.jpeg *.png *.bmp *.webp"),
                ("所有文件", "*.*")
            ]
        )
        if filename:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, filename)

    def _recognize(self):
        """执行动物识别"""
        image_path = self.path_entry.get().strip().strip('"')

        # 验证输入
        if not image_path:
            messagebox.showwarning("提示", "请先选择图片文件")
            return

        if not os.path.exists(image_path):
            messagebox.showerror("错误", f"文件不存在：{image_path}")
            return

        # 开始识别
        self.status_label.config(text="⏳ 正在识别中，请稍候...")
        self.recognize_btn.config(state="disabled")
        self.root.update()

        try:
            # 调用百度AI接口
            with open(image_path, 'rb') as f:
                image = f.read()

            result = client.animalDetect(image)

            # 显示结果
            self._display_result(image_path, result)
            self.status_label.config(text="✅ 识别完成")

        except Exception as e:
            messagebox.showerror("错误", f"识别失败：{str(e)}")
            self.status_label.config(text="❌ 识别失败")

        finally:
            self.recognize_btn.config(state="normal")

    def _display_result(self, image_path, result):
        """显示识别结果"""
        self.result_text.delete(1.0, tk.END)

        # 基本信息
        self.result_text.insert(tk.END, "=" * 55 + "\n")
        self.result_text.insert(tk.END, f"📷 图片：{os.path.basename(image_path)}\n")
        self.result_text.insert(tk.END, f"⏰ 时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        self.result_text.insert(tk.END, f"👤 学号：{STUDENT_ID}  姓名：{STUDENT_NAME}\n")
        self.result_text.insert(tk.END, "=" * 55 + "\n\n")

        # 识别结果
        if 'result' in result and result['result']:
            self.result_text.insert(tk.END, "🐾 识别结果（按置信度排序）：\n\n")

            for i, item in enumerate(result['result'][:8], 1):
                name = item['name']
                score = float(item['score']) * 100

                # 置信度评价
                if score >= 80:
                    stars = "⭐⭐⭐⭐⭐"
                    level = "非常确定"
                elif score >= 60:
                    stars = "⭐⭐⭐⭐"
                    level = "比较确定"
                elif score >= 40:
                    stars = "⭐⭐⭐"
                    level = "可能正确"
                elif score >= 20:
                    stars = "⭐⭐"
                    level = "不太确定"
                else:
                    stars = "⭐"
                    level = "疑似"

                self.result_text.insert(tk.END, f"  {i}. {name}\n")
                self.result_text.insert(tk.END, f"     置信度：{score:.2f}%  {stars} {level}\n\n")

            # 保存到历史记录
            self._save_history(image_path, result['result'])

        else:
            self.result_text.insert(tk.END, "❌ 未识别出动物\n\n")
            self.result_text.insert(tk.END, "可能原因：\n")
            self.result_text.insert(tk.END, "  • 图片中没有动物\n")
            self.result_text.insert(tk.END, "  • 图片太模糊\n")
            self.result_text.insert(tk.END, "  • 动物特征不明显\n")

    def _save_history(self, image_path, result):
        """保存识别历史"""
        with open('识别历史.txt', 'a', encoding='utf-8') as f:
            f.write(f"\n{'=' * 55}\n")
            f.write(f"时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"图片：{image_path}\n")
            f.write(f"学号：{STUDENT_ID}  姓名：{STUDENT_NAME}\n")
            f.write("识别结果：\n")
            for item in result[:5]:
                score = float(item['score']) * 100
                f.write(f"  - {item['name']}: {score:.2f}%\n")
            f.write(f"{'=' * 55}\n")


# 程序入口
if __name__ == '__main__':
    root = tk.Tk()
    app = AnimalRecognitionApp(root)
    root.mainloop()