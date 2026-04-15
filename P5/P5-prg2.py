text = input("请输入字符串：")

count = 0
ok = False  # 表示当前是否在单词内
for char in text:
    if char != " ":
        if not ok:
            count += 1
            ok = True
    else:
        ok = False

print("单词个数", count)
