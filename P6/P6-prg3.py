import os
import shutil

# 锁定脚本所在的真实路径
base_dir = os.path.dirname(os.path.abspath(__file__))

# 定义目标文件夹和压缩包的路径
target_folder = os.path.join(base_dir, "python_code")
zip_path = os.path.join(base_dir, "python_code")

print(f"正在扫描目录：{base_dir}")

# 创建文件夹
os.makedirs(target_folder, exist_ok=True)

print("正在查找 .py 文件")
# 查找并复制 .py 文件
for filename in os.listdir(base_dir):
    if filename.endswith(".py"):

        source = os.path.join(base_dir, filename)
        dest = os.path.join(target_folder, filename)
        shutil.copy2(source, dest)
        print(f"已复制：{filename}")

# 压缩文件夹
print(f"正在压缩文件夹")
shutil.make_archive(zip_path, "zip", target_folder)

print("压缩完成！")
