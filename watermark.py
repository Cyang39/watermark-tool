"""
将 input 文件夹内的图片叠加红色文件名水印
- 文字倾斜 45°
- 居中放置，占图片宽度 85%
- 输出到 output 文件夹
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")

# 支持的图片格式
SUPPORTED_EXTS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp"}


def get_font(size: int) -> ImageFont.FreeTypeFont:
    """获取字体，优先使用系统自带中文字体"""
    # Windows 常见中文字体路径（优先粗体）
    font_paths = [
        "C:/Windows/Fonts/msyhbd.ttc",     # 微软雅黑粗体
        "C:/Windows/Fonts/msyh.ttc",       # 微软雅黑
        "C:/Windows/Fonts/simhei.ttf",     # 黑体
        "C:/Windows/Fonts/arialbd.ttf",    # Arial Bold
        "C:/Windows/Fonts/arial.ttf",      # Arial
        "C:/Windows/Fonts/simsun.ttc",     # 宋体
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            return ImageFont.truetype(fp, size)
    # 回退到默认字体
    return ImageFont.load_default()


def process_image(input_path: Path, output_path: Path) -> None:
    """处理单张图片：叠加文件名水印"""
    img = Image.open(input_path).convert("RGBA")
    w, h = img.size

    # ——— 创建文字图层 ———
    filename = input_path.stem  # 不含扩展名

    # 目标文字宽度 = 图片宽度的 85%
    target_text_width = int(w * 0.85)

    # 二分搜索合适的字体大小
    lo, hi = 1, max(w, h)
    best_size = 1
    while lo <= hi:
        mid = (lo + hi) // 2
        font = get_font(mid)
        bbox = font.getbbox(filename)
        text_w = bbox[2] - bbox[0]
        if text_w <= target_text_width:
            best_size = mid
            lo = mid + 1
        else:
            hi = mid - 1

    font = get_font(best_size)
    bbox = font.getbbox(filename)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]

    # 创建独立透明图层，尺寸足够容纳旋转后的文字
    diag = int((text_w ** 2 + text_h ** 2) ** 0.5) + 20
    txt_layer = Image.new("RGBA", (diag, diag), (0, 0, 0, 0))
    txt_draw = ImageDraw.Draw(txt_layer)

    # 在图层正中间绘制文字
    tx = (diag - text_w) // 2
    ty = (diag - text_h) // 2
    txt_draw.text((tx, ty), filename, font=font, fill=(255, 0, 0, 200))  # 红色半透明

    # 旋转 45°
    rotated = txt_layer.rotate(45, expand=False, resample=Image.Resampling.BICUBIC)

    # 将旋转后的文字粘贴到原图中央
    rw, rh = rotated.size
    paste_x = (w - rw) // 2
    paste_y = (h - rh) // 2

    img.paste(rotated, (paste_x, paste_y), rotated)  # 用自身做 mask 实现透明叠加

    # 转回 RGB 保存
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # 保持原后缀，默认存为 PNG 以保留质量
    out_path = output_path.with_suffix(".png")
    img.convert("RGB").save(out_path, "PNG")
    print(f"  ✓ {input_path.name} -> {out_path.name}")


def main():
    INPUT_DIR.mkdir(parents=True, exist_ok=True)

    image_files = sorted(
        f for f in INPUT_DIR.iterdir()
        if f.is_file() and f.suffix.lower() in SUPPORTED_EXTS
    )

    if not image_files:
        print("❌ input 文件夹中没有找到图片文件。")
        print(f"   支持的格式: {', '.join(SUPPORTED_EXTS)}")
        return

    print(f"找到 {len(image_files)} 张图片，开始处理...\n")

    for img_path in image_files:
        out_path = OUTPUT_DIR / img_path.name
        try:
            process_image(img_path, out_path)
        except Exception as e:
            print(f"  ✗ {img_path.name} 处理失败: {e}")

    print(f"\n✅ 完成！输出文件夹: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
