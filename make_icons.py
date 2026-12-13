#!/usr/bin/env python3
"""후쿠오카 연습 앱 아이콘 생성 (하늘색 배경 + 진한 빨간 원 + FUKUOKA OUTREACH MISSION).

PIL로 깔끔하게 그립니다. 512x512 슈퍼샘플링 후 512 / 192 PNG로 저장.
"""
from PIL import Image, ImageDraw, ImageFont

SKY_TOP = (102, 174, 255)      # #66aeff
SKY_BOTTOM = (122, 188, 255)   # #7abcff
RED_CIRCLE = (242, 8, 60)      # #f2083c (선명한 진홍/레드)
TEXT_MAIN = (255, 250, 240)    # 따뜻한 아이보리/화이트
TEXT_STROKE = (68, 24, 38)     # 경계선 가독성용 은은한 짙은 테두리

FONT_PATH = "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"


def draw_tracked_text(draw, center_x, center_y, text, font, fill, stroke_fill, stroke_width, tracking):
    widths = []
    for ch in text:
        bbox = draw.textbbox((0, 0), ch, font=font)
        widths.append(bbox[2] - bbox[0])
    total_w = sum(widths) + tracking * (len(text) - 1)
    # 세로 중앙 보정
    full_bbox = draw.textbbox((0, 0), text, font=font)
    text_h = full_bbox[3] - full_bbox[1]
    y = center_y - text_h / 2 - full_bbox[1]

    x = center_x - total_w / 2
    for ch, w in zip(text, widths):
        draw.text(
            (x, y),
            ch,
            font=font,
            fill=fill,
            stroke_width=stroke_width,
            stroke_fill=stroke_fill,
        )
        x += w + tracking


def make(size, path):
    S = 4
    W = 512 * S
    img = Image.new("RGB", (W, W), SKY_TOP)
    d = ImageDraw.Draw(img)

    # 부드러운 하늘색 배경 그라데이션
    for y in range(W):
        t = y / (W - 1)
        r = round(SKY_TOP[0] + (SKY_BOTTOM[0] - SKY_TOP[0]) * t)
        g = round(SKY_TOP[1] + (SKY_BOTTOM[1] - SKY_TOP[1]) * t)
        b = round(SKY_TOP[2] + (SKY_BOTTOM[2] - SKY_TOP[2]) * t)
        d.line([(0, y), (W, y)], fill=(r, g, b))

    # 중앙 빨간 원 (안드로이드/아이폰 마스커블 안전영역 고려: 지름 65% = 332px)
    cx = W // 2
    cy = int(268 * S)
    rad = int(166 * S)
    d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=RED_CIRCLE)

    # 3줄 텍스트 (원본 사진 구도: FUKUOKA / OUTREACH / MISSION)
    f_top = ImageFont.truetype(FONT_PATH, 48 * S)
    f_mid = ImageFont.truetype(FONT_PATH, 54 * S)
    f_bot = ImageFont.truetype(FONT_PATH, 52 * S)

    draw_tracked_text(d, cx, 114 * S, "FUKUOKA", f_top, TEXT_MAIN, TEXT_STROKE, 2 * S, 5 * S)
    draw_tracked_text(d, cx, 224 * S, "OUTREACH", f_mid, TEXT_MAIN, TEXT_STROKE, 2 * S, 3 * S)
    draw_tracked_text(d, cx, 322 * S, "MISSION", f_bot, TEXT_MAIN, TEXT_STROKE, 2 * S, 5 * S)

    img = img.resize((size, size), Image.LANCZOS)
    img.save(path, "PNG", optimize=True)
    print("saved", path, img.size)


if __name__ == "__main__":
    make(512, "icon-512.png")
    make(192, "icon-192.png")
