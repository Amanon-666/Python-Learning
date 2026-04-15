str = input("请输入字符串：")
ascii_list = []

for i in range(len(str)):
    char = str[i]
    code = ord(char)
    ascii_list.append(code)

print(ascii_list)
