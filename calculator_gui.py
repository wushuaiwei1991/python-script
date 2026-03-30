import math
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Union


class Calculator:
    """计算器业务逻辑类"""
    
    def __init__(self):
        self.history = []
        self.current = ""
        self.operator = None
        self.previous = ""
    
    def add(self, a, b):
        """加法"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """减法"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """乘法"""
        result = a * b
        self.history.append(f"{a} × {b} = {result}")
        return result
    
    def divide(self, a, b):
        """除法"""
        if b == 0:
            return None
        result = a / b
        self.history.append(f"{a} ÷ {b} = {result:.4f}")
        return result
    
    def power(self, a, b):
        """幂运算"""
        result = a ** b
        self.history.append(f"{a} ^ {b} = {result}")
        return result
    
    def sqrt(self, a):
        """平方根"""
        if a < 0:
            return None
        result = math.sqrt(a)
        self.history.append(f"√{a} = {result:.4f}")
        return result


class CalculatorGUI:
    """计算器GUI类"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("简单计算器")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # 设置风格
        style = ttk.Style()
        style.theme_use("clam")
        
        self.calc = Calculator()
        self.current_input = ""
        self.operator = None
        self.previous_value = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """构建用户界面"""
        # 主容器
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 显示屏框架
        display_frame = ttk.LabelFrame(main_frame, text="显示", padding="10")
        display_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.display = tk.Entry(display_frame, font=("Arial", 24), 
                               justify=tk.RIGHT, state="readonly")
        self.display.pack(fill=tk.X, pady=5)
        
        # 方程式显示
        self.equation_display = tk.Entry(display_frame, font=("Arial", 12), 
                                        justify=tk.RIGHT, state="readonly", 
                                        fg="#666")
        self.equation_display.pack(fill=tk.X)
        
        # 按钮框架
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # 按钮布局
        buttons = [
            ["(", ")", "DEL", "C"],
            ["√", "^", "÷", "×"],
            ["7", "8", "9", "-"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "="],
            ["0", ".", "", ""],
        ]
        
        for row in buttons:
            row_frame = ttk.Frame(button_frame)
            row_frame.pack(fill=tk.BOTH, expand=True, pady=2)
            
            for btn_text in row:
                if btn_text == "":
                    ttk.Frame(row_frame).pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=2)
                else:
                    self.create_button(row_frame, btn_text)
        
        # 历史记录框架
        history_frame = ttk.LabelFrame(main_frame, text="计算历史", padding="10")
        history_frame.pack(fill=tk.BOTH, expand=True)
        
        # 滚动条
        scrollbar = ttk.Scrollbar(history_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_text = tk.Text(history_frame, height=6, width=50, 
                                   yscrollcommand=scrollbar.set, font=("Courier", 9))
        self.history_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.history_text.yview)
        
        # 底部按钮框架
        footer_frame = ttk.Frame(main_frame)
        footer_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(footer_frame, text="清除历史", 
                  command=self.clear_history).pack(side=tk.LEFT, padx=2)
        ttk.Button(footer_frame, text="退出", 
                  command=self.root.quit).pack(side=tk.RIGHT, padx=2)
    
    def create_button(self, parent, text):
        """创建按钮"""
        # 按钮颜色配置
        if text in ["=", "C", "DEL"]:
            btn = tk.Button(parent, text=text, font=("Arial", 14, "bold"),
                           bg="#ff6b6b", fg="white", activebackground="#ff5252",
                           relief=tk.FLAT, command=lambda: self.on_button_click(text))
            fg_color = "white"
        elif text in ["÷", "×", "-", "+", "√", "^"]:
            btn = tk.Button(parent, text=text, font=("Arial", 14, "bold"),
                           bg="#4CAF50", fg="white", activebackground="#45a049",
                           relief=tk.FLAT, command=lambda: self.on_button_click(text))
            fg_color = "white"
        else:
            btn = tk.Button(parent, text=text, font=("Arial", 14),
                           bg="#e0e0e0", activebackground="#d0d0d0",
                           relief=tk.FLAT, command=lambda: self.on_button_click(text))
            fg_color = "black"
        
        btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=2)
    
    def on_button_click(self, char):
        """处理按钮点击"""
        try:
            if char == "C":
                self.current_input = ""
                self.operator = None
                self.previous_value = None
                self.update_display()
            
            elif char == "DEL":
                self.current_input = self.current_input[:-1]
                self.update_display()
            
            elif char in ["÷", "×", "-", "+"]:
                if self.current_input:
                    if self.previous_value is None:
                        self.previous_value = float(self.current_input)
                    else:
                        self.calculate()
                    self.operator = char
                    self.current_input = ""
                    self.update_display()
            
            elif char == "=":
                self.calculate()
            
            elif char == "√":
                if self.current_input:
                    value = float(self.current_input)
                    if value < 0:
                        messagebox.showerror("错误", "不能对负数开平方！")
                        return
                    result = self.calc.sqrt(value)
                    self.current_input = str(result)
                    self.update_display()
                    self.update_history()
            
            elif char == "^":
                if self.current_input:
                    if self.previous_value is None:
                        self.previous_value = float(self.current_input)
                    else:
                        self.calculate()
                    self.operator = char
                    self.current_input = ""
                    self.update_display()
            
            elif char == "(":
                # 简单实现括号（可选）
                self.current_input += "("
                self.update_display()
            
            elif char == ")":
                self.current_input += ")"
                self.update_display()
            
            else:
                # 数字或小数点
                if char == "." and "." in self.current_input:
                    return
                self.current_input += char
                self.update_display()
        
        except Exception as e:
            messagebox.showerror("错误", f"计算出错: {str(e)}")
    
    def calculate(self):
        """执行计算"""
        try:
            if self.operator and self.previous_value is not None and self.current_input:
                current = float(self.current_input)
                
                if self.operator == "+":
                    result = self.calc.add(self.previous_value, current)
                elif self.operator == "-":
                    result = self.calc.subtract(self.previous_value, current)
                elif self.operator == "×":
                    result = self.calc.multiply(self.previous_value, current)
                elif self.operator == "÷":
                    result = self.calc.divide(self.previous_value, current)
                    if result is None:
                        messagebox.showerror("错误", "不能除以0！")
                        return
                elif self.operator == "^":
                    result = self.calc.power(self.previous_value, current)
                
                self.current_input = str(result)
                self.operator = None
                self.previous_value = None
                self.update_display()
                self.update_history()
        
        except ValueError:
            messagebox.showerror("错误", "无效的输入！")
    
    def update_display(self):
        """更新显示屏"""
        self.display.config(state=tk.NORMAL)
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current_input if self.current_input else "0")
        self.display.config(state="readonly")
        
        # 更新方程式显示
        equation = ""
        if self.previous_value is not None:
            equation = f"{self.previous_value}"
            if self.operator:
                equation += f" {self.operator}"
            if self.current_input:
                equation += f" {self.current_input}"
        
        self.equation_display.config(state=tk.NORMAL)
        self.equation_display.delete(0, tk.END)
        self.equation_display.insert(0, equation)
        self.equation_display.config(state="readonly")
    
    def update_history(self):
        """更新历史記录显示"""
        self.history_text.config(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        
        if self.calc.history:
            for i, record in enumerate(self.calc.history, 1):
                self.history_text.insert(tk.END, f"{i}. {record}\n")
        else:
            self.history_text.insert(tk.END, "还没有计算历史")
        
        self.history_text.config(state=tk.DISABLED)
    
    def clear_history(self):
        """清除历史记录"""
        self.calc.history = []
        self.update_history()


def main():
    """主程序"""
    root = tk.Tk()
    gui = CalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
