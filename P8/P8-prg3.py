class Coordinate(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def getX(self):
        return self.x

    def getY(self):
        return self.y

    def __str__(self):
        return "<" + str(self.getX()) + "," + str(self.getY()) + ">"

    def eq(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Coordinate({self.x},{self.y})"

if __name__ == "__main__":
    c1 = Coordinate(1, 8)
    print("str()方法输出：", str(c1))
    print("repr()方法输出：", repr(c1))
    c2 = Coordinate(1, 8)
    print("两个对象是否相等：", c1.eq(c2))
