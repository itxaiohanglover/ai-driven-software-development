import os
import argparse
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import sys
import traceback

# =========================
# 1. 可见水印（居中）
# =========================
def add_visible_watermark(im, text="文艺倾年", opacity=140, font_size_ratio=0.055):
    print("🔹 执行: add_visible_watermark")
    width, height = im.size

    txt_layer = Image.new("RGBA", im.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(txt_layer)

    font_size = int(width * font_size_ratio)

    # 相对路径加载字体
    font_path = os.path.join(os.path.dirname(__file__), "../assets/word/msyh.ttc")
    font_path = os.path.abspath(font_path)
    if not os.path.isfile(font_path):
        raise FileNotFoundError(f"字体文件未找到: {font_path}")
    font = ImageFont.truetype(font_path, font_size)
    print(f"🔹 使用字体: {font_path}")

    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]

    x = (width - text_w) // 2
    y = (height - text_h) // 2

    # 阴影
    draw.text((x + 2, y + 2), text, font=font, fill=(0, 0, 0, 60))

    # 主水印
    draw.text((x, y), text, font=font, fill=(255, 255, 255, opacity))

    return Image.alpha_composite(im, txt_layer)


# =========================
# 2. 隐写水印（LSB）
# =========================
def text_to_bits(text):
    print("🔹 执行: text_to_bits")
    data = "AIWM|" + text  # 标记头
    bits = ''.join([format(ord(c), '08b') for c in data])
    bits += '00000000'  # 结束符
    return bits


def embed_lsb(image, text="文艺倾年"):
    print("🔹 执行: embed_lsb")
    img = image.convert("RGB")
    arr = np.array(img)

    h, w, _ = arr.shape
    bits = text_to_bits(text)

    idx = 0
    for i in range(h):
        for j in range(w):
            for k in range(3):
                if idx >= len(bits):
                    return Image.fromarray(arr)
                bit = int(bits[idx])
                arr[i, j, k] = (arr[i, j, k] & 254) | bit
                idx += 1

    return Image.fromarray(arr)


# =========================
# 3. 处理单张图片（覆盖原文件）
# =========================
def process_image(file_path, text, opacity, use_stego=True):
    try:
        print(f"📂 处理文件: {file_path}")
        im = Image.open(file_path).convert("RGBA")

        # 可见水印
        im = add_visible_watermark(im, text=text, opacity=opacity)

        # 隐写水印（隐藏信息）
        if use_stego:
            im = embed_lsb(im, text=text)

        # 覆盖原文件
        im.convert("RGB").save(file_path, quality=100)
        print(f"✅ 完成水印处理: {file_path}")

    except Exception as e:
        print(f"❌ 处理文件 {file_path} 时出错: {e}")
        traceback.print_exc()


# =========================
# 4. 批处理目录
# =========================
def process_directory(input_dir, text, opacity, use_stego=True):
    print(f"📂 开始处理目录: {input_dir}")
    processed_any = False
    for root, _, files in os.walk(input_dir):
        for file in files:
            if file.lower().endswith((".png", ".jpg", ".jpeg")):
                file_path = os.path.join(root, file)
                process_image(file_path, text, opacity, use_stego)
                processed_any = True
    if not processed_any:
        print("⚠️ 目录中未找到可处理的图片文件，但成功读取目录。")


# =========================
# 5. CLI
# =========================
def main():
    try:
        parser = argparse.ArgumentParser()
        parser.add_argument("--input", required=True, help="要处理的图片文件或目录")
        parser.add_argument("--text", default="文艺倾年", help="水印文字")
        parser.add_argument("--opacity", type=int, default=140, help="水印透明度")
        parser.add_argument("--stego", action="store_true", help="启用隐写水印")

        args = parser.parse_args()

        if os.path.isfile(args.input):
            print("📂 输入为单文件")
            process_image(args.input, args.text, args.opacity, args.stego)
        elif os.path.isdir(args.input):
            print("📂 输入为目录")
            process_directory(args.input, args.text, args.opacity, args.stego)
        else:
            print(f"❌ 输入路径不存在: {args.input}")
            sys.exit(1)

        print("🎉 脚本执行完成，无致命错误")

    except ModuleNotFoundError as e:
        print(f"❌ 缺少依赖库: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 脚本执行出错: {e}")
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()