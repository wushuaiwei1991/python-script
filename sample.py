import math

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


def display_menu():
    """显示菜单"""
    print("\n" + "="*40)
    print("         简单计算器")
    print("="*40)
    print("1. 加法 (+)")
    print("2. 减法 (-)")
    print("3. 乘法 (×)")
    print("4. 除法 (÷)")
    print("5. 幂运算 (^)")
    print("6. 平方根 (√)")
    print("7. 查看历史")
    print("8. 清除历史")
    print("0. 退出")
    print("="*40)


def main():
    """主程序"""
    calc = Calculator()
    
    while True:
        display_menu()
        choice = input("请选择操作 (0-8): ").strip()
        
        if choice == '0':
            print("感谢使用计算器，再见！")
            break
        
        elif choice == '1':
            try:
                a = float(input("输入第一个数字: "))
                b = float(input("输入第二个数字: "))
                result = calc.add(a, b)
                print(f"结果: {result}")
            except ValueError:
                print("错误：请输入有效的数字")
        
        elif choice == '2':
            try:
                a = float(input("输入第一个数字: "))
                b = float(input("输入第二个数字: "))
                result = calc.subtract(a, b)
                print(f"结果: {result}")
            except ValueError:
                print("错误：请输入有效的数字")
        
        elif choice == '3':
            try:
                a = float(input("输入第一个数字: "))
                b = float(input("输入第二个数字: "))
                result = calc.multiply(a, b)
                print(f"结果: {result}")
            except ValueError:
                print("错误：请输入有效的数字")
        
        elif choice == '4':
            try:
                a = float(input("输入被除数: "))
                b = float(input("输入除数: "))
                result = calc.divide(a, b)
                print(f"结果: {result}")
            except ValueError:
                print("错误：请输入有效的数字")
        
        elif choice == '5':
            try:
                a = float(input("输入底数: "))
                b = float(input("输入指数: "))
                result = calc.power(a, b)
                print(f"结果: {result}")
            except ValueError:
                print("错误：请输入有效的数字")
        
        elif choice == '6':
            try:
                a = float(input("输入数字: "))
                result = calc.sqrt(a)
                print(f"结果: {result}")
            except ValueError:
                print("错误：请输入有效的数字")
        
        elif choice == '7':
            history = calc.show_history()
            print("\n计算历史:")
            print(history)
        
        elif choice == '8':
            calc.clear_history()
            print("历史已清除")
        
        else:
            print("无效选择，请重试")


if __name__ == "__main__":
    main()