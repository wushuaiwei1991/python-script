import math
from typing import Union

class Calculator:
    """简单的计算器类"""
    
    def __init__(self):
        self.history = []
    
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
            return "错误：不能除以0"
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
            return "错误：不能对负数开平方"
        result = math.sqrt(a)
        self.history.append(f"√{a} = {result:.4f}")
        return result
    
    def show_history(self):
        """显示计算历史"""
        if not self.history:
            return "还没有计算历史"
        return "\n".join(self.history)
    
    def clear_history(self):
        """清除历史"""
        self.history = []


def print_separator(title=""):
    """打印分隔线"""
    sep = "═" * 50
    if title:
        print(f"\n{sep}")
        print(f"║  {title:<46}║")
        print(sep)
    else:
        print(sep)


def display_menu():
    """显示菜单"""
    print_separator("计算器菜单")
    menu_items = [
        ("1", "加法 (+)"),
        ("2", "减法 (-)"),
        ("3", "乘法 (×)"),
        ("4", "除法 (÷)"),
        ("5", "幂运算 (^)"),
        ("6", "平方根 (√)"),
        ("7", "查看历史"),
        ("8", "清除历史"),
        ("0", "退出程序"),
    ]
    for key, operation in menu_items:
        print(f"  {key}. {operation}")
    print_separator()


def get_number(prompt="输入数字"):
    """获取用户输入的数字，带有错误处理"""
    while True:
        try:
            value = float(input(f"  • {prompt}: "))
            return value
        except ValueError:
            print("  ✗ 错误：请输入有效的数字！")


def display_result(result: Union[str, float]):
    """显示计算结果"""
    if isinstance(result, str):
        print(f"  ✗ {result}")
    else:
        print(f"  ✓ 结果: {result}")


def handle_binary_operation(calc: Calculator, operation_func, 
                           prompt1="第一个数字", prompt2="第二个数字"):
    """处理二元运算"""
    print_separator()
    a = get_number(prompt1)
    b = get_number(prompt2)
    result = operation_func(a, b)
    display_result(result)


def main():
    """主程序"""
    calc = Calculator()
    print_separator("欢迎使用简单计算器")
    
    while True:
        display_menu()
        choice = input("请选择操作 (0-8): ").strip()
        
        if choice == '0':
            print_separator()
            print("  感谢使用计算器，再见！")
            print_separator()
            break
        
        elif choice == '1':
            handle_binary_operation(calc, calc.add, "第一个数", "第二个数")
        
        elif choice == '2':
            handle_binary_operation(calc, calc.subtract, "被减数", "减数")
        
        elif choice == '3':
            handle_binary_operation(calc, calc.multiply, "第一个数", "第二个数")
        
        elif choice == '4':
            handle_binary_operation(calc, calc.divide, "被除数", "除数")
        
        elif choice == '5':
            handle_binary_operation(calc, calc.power, "底数", "指数")
        
        elif choice == '6':
            print_separator()
            a = get_number("输入数字")
            result = calc.sqrt(a)
            display_result(result)
        
        elif choice == '7':
            print_separator("计算历史")
            history = calc.show_history()
            if history == "还没有计算历史":
                print(f"  • {history}")
            else:
                for i, record in enumerate(history.split("\n"), 1):
                    print(f"  {i}. {record}")
            print_separator()
        
        elif choice == '8':
            calc.clear_history()
            print_separator()
            print("  ✓ 历史已清除")
            print_separator()
        
        else:
            print_separator()
            print("  ✗ 无效选择，请输入 0-8")
            print_separator()


if __name__ == "__main__":
    main()