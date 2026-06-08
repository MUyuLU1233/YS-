import os

# 需要创建 __init__.py 的文件夹列表
folders = [
    r"G:\YS\utils",
    r"G:\YS\gui",
    r"G:\YS\gui\components"
]

for folder in folders:
    init_file = os.path.join(folder, "__init__.py")
    if not os.path.exists(init_file):
        with open(init_file, 'w') as f:
            pass  # 创建空文件
        print(f"已创建: {init_file}")
    else:
        print(f"已存在: {init_file}")