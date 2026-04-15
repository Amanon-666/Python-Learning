import datetime

current_year = datetime.date.today().year

name = input("请输入姓名：")
birth_year = int(input("请输入出生年份："))

age = current_year - birth_year

print(str.format("姓名：{}，年龄：{}", name, age))
