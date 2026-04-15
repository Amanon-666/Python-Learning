print("请输入字符串（最多100行，输入空行结束）：")
lines = []

while True:
    if len(lines) >= 100:
        break
    line = input()

    if line == "":
        break

    lines.append(line)

for i, text in enumerate(lines):
    print(f"第{i+1}行的长度是：{len(text)}")
