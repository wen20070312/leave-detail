# -*- coding: utf-8 -*-
"""生成 Android 启动图标（蓝色圆角底 + 白色日历 + 对勾）。"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, "..", "android", "app", "src", "main", "res"))

S = 1024  # 先在大尺寸画布上绘制，再缩小保证边缘平滑
BLUE = (67, 111, 254, 255)      # #436FFE
WHITE = (255, 255, 255, 255)


def rounded_rect(draw, box, radius, fill):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=radius, fill=fill)


def render_legacy():
    """带圆角背景的完整图标（API 24/25 使用）。"""
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # 背景圆角方形（留一点边距更接近系统图标观感）
    rounded_rect(d, (40, 40, S - 40, S - 40), 210, BLUE)

    # 日历主体
    rounded_rect(d, (232, 268, 792, 792), 72, WHITE)
    # 日历顶部挂环
    d.rounded_rectangle((338, 196, 398, 316), radius=30, fill=WHITE)
    d.rounded_rectangle((626, 196, 686, 316), radius=30, fill=WHITE)
    # 顶部横条（用蓝色切出头部区域）
    d.line((300, 430, 724, 430), fill=BLUE, width=26)
    # 对勾
    d.line([(392, 600), (486, 694), (644, 520)], fill=BLUE, width=62, joint="curve")
    d.ellipse((392 - 31, 600 - 31, 392 + 31, 600 + 31), fill=BLUE)
    d.ellipse((644 - 31, 520 - 31, 644 + 31, 520 + 31), fill=BLUE)
    return img.resize((S, S), Image.LANCZOS)


def render_foreground():
    """自适应图标前景（108dp 画布，图形落在中间 66dp 安全区内）。"""
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    k = S / 108.0
    # 日历主体：x 30..78, y 36..84
    rounded_rect(d, (30 * k, 36 * k, 78 * k, 84 * k), 8 * k, WHITE)
    # 挂环
    d.rounded_rectangle((39 * k, 31 * k, 45 * k, 44 * k), radius=3 * k, fill=WHITE)
    d.rounded_rectangle((63 * k, 31 * k, 69 * k, 44 * k), radius=3 * k, fill=WHITE)
    # 头部横条
    d.line((34 * k, 50 * k, 74 * k, 50 * k), fill=BLUE, width=int(2.6 * k))
    # 对勾
    w = int(5.6 * k)
    d.line([(42 * k, 66 * k), (51 * k, 75 * k), (67 * k, 58 * k)], fill=BLUE, width=w, joint="curve")
    r = w / 2.0
    for px, py in ((42 * k, 66 * k), (67 * k, 58 * k)):
        d.ellipse((px - r, py - r, px + r, py + r), fill=BLUE)
    return img


def main():
    # 各密度 mipmap
    densities = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
    legacy = render_legacy()
    for name, size in densities.items():
        out_dir = os.path.join(RES, "mipmap-" + name)
        os.makedirs(out_dir, exist_ok=True)
        legacy.resize((size, size), Image.LANCZOS).save(os.path.join(out_dir, "ic_launcher.png"))
    # 高分辨率 PNG 备用（自适应图标前景的可选兜底不需要，这里只保存一张预览）
    os.makedirs(os.path.join(HERE, "preview"), exist_ok=True)
    legacy.resize((256, 256), Image.LANCZOS).save(os.path.join(HERE, "preview", "icon_preview.png"))
    print("icons generated")


if __name__ == "__main__":
    main()
