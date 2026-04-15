import math

class Circle:
    def __init__(self, x, y, r, color):
        self.x = x
        self.y = y
        self.r = r
        self.color = color

    def get_perimeter(self):
        return 2 * math.pi * self.r

    def get_area(self):
        return math.pi * (self.r**2)

    def show_info(self):
        print(f"颜色：{self.color}")
        print(f"圆心位置: ({self.x}, {self.y})")
        print(f"半径: {self.r}")
        print(f"周长: {self.get_perimeter():.2f}")
        print(f"面积: {self.get_area():.2f}")


if __name__ == "__main__":
    try:
        x = float(input("输入圆心横坐标："))
        y = float(input("输入圆心纵坐标："))
        r = float(input("输入半径："))
        if r <= 0:
            print("半径输入错误！")
        else:
            color = input("输入颜色：")
            circle = Circle(x, y, r, color)
            circle.show_info()
    except ValueError:
        print("输入错误，程序退出")
