import os

folder_path = input("请输入要合并的文件夹路径：")

if not os.path.exists(folder_path):
    print("无法找到！")
else:
    with open("all.txt", "w", encoding="utf-8") as f_out:

        for filename in os.listdir(folder_path):
            if filename.endswith(".txt"):
                full_path = os.path.join(folder_path, filename)

                if os.path.isfile(full_path):
                    print(f"正在合并：{filename}")

                    with open(full_path, "r", encoding="utf-8") as f_in:
                        f_out.write(f_in.read())
                        f_out.write("\n")

    print("\n合并完成！结果保存在 all.txt")
