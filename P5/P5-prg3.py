text = input("请输入列表元素：")
my_list = [int(x) for x in text.split()]  # 将字符转化为数字并进行分割
result = []
for char in my_list:
    if char not in result:
        result.append(char)

print("去重结果：", result)
