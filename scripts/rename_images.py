import os
import argparse
import shutil

def rename_images(input_dir):
    # 获取原文件夹名字
    base_name = os.path.basename(os.path.normpath(input_dir))
    parent_dir = os.path.dirname(os.path.normpath(input_dir))

    # 新目录：new_原文件夹名
    new_dir = os.path.join(parent_dir, f"new_{base_name}")
    os.makedirs(new_dir, exist_ok=True)

    # 支持的图片格式
    valid_ext = (".png", ".jpg", ".jpeg", ".bmp", ".gif", ".svg")

    # 获取所有图片文件并排序（保证顺序稳定）
    files = sorted([
        f for f in os.listdir(input_dir)
        if f.lower().endswith(valid_ext)
    ])

    if not files:
        print("⚠️ 目录中没有图片文件")
        return

    print(f"📂 输入目录: {input_dir}")
    print(f"📂 输出目录: {new_dir}")

    # 开始重命名
    for idx, file in enumerate(files, start=1):
        old_path = os.path.join(input_dir, file)

        # 保留原扩展名
        ext = os.path.splitext(file)[1]


        new_name = f"图2-{idx}{ext}"
        new_path = os.path.join(new_dir, new_name)

        # 复制 + 重命名
        shutil.copy2(old_path, new_path)

        print(f"✅ {file} → {new_name}")

    print("🎉 全部处理完成！")


def main():
    parser = argparse.ArgumentParser(description="批量重命名图片")
    parser.add_argument("--input", required=True, help="输入图片目录")

    args = parser.parse_args()

    rename_images(args.input)


if __name__ == "__main__":
    main()