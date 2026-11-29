import os
import argparse
from PIL import Image
import numpy as np

# =========================
# 提取 LSB 位
# =========================
def extract_bits(img):
    arr = np.array(img.convert("RGB"))
    bits = []

    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            for k in range(3):
                bits.append(str(arr[i, j, k] & 1))

    return bits

# =========================
# 二进制转文本
# =========================
def bits_to_text(bits):
    chars = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        if len(byte) < 8:
            break
        value = int(''.join(byte), 2)
        if value == 0:
            break
        chars.append(chr(value))
    return ''.join(chars)

# =========================
# 检测单张图片是否有水印
# =========================
def detect(img_path):
    img = Image.open(img_path)
    bits = extract_bits(img)
    text = bits_to_text(bits)

    if "AIWM|" in text:
        return True, text.split("AIWM|")[-1]
    return False, text

# =========================
# 扫描文件或目录
# =========================
def scan(path):
    # 如果是单文件
    if os.path.isfile(path):
        files = [path]
    # 如果是目录
    elif os.path.isdir(path):
        files = []
        for root, _, fs in os.walk(path):
            for f in fs:
                if f.lower().endswith((".png", ".jpg", ".jpeg")):
                    files.append(os.path.join(root, f))
    else:
        raise FileNotFoundError(f"❌ 错误：路径 '{path}' 不存在！")

    if not files:
        raise FileNotFoundError(f"❌ 错误：在路径 '{path}' 中未找到任何图片文件！")

    fail_count = 0
    for p in files:
        ok, txt = detect(p)
        if ok:
            print("✔ 命中水印:", "->", p)
        else:
            print("❌ 未检测到 ->", p)
            fail_count += 1

    # 返回失败数量，GitHub Actions 可以根据这个阻止提交
    return fail_count

# =========================
# CLI
# =========================
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="图片路径或目录")
    args = parser.parse_args()

    print("🔍 开始检测（修复版LSB）...\n")
    fails = scan(args.input)
    print("\n🎯 完成")

    if fails > 0:
        exit(1)  # 有图片没有水印，GitHub Actions 会判定失败