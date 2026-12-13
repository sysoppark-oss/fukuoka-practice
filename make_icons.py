#!/usr/bin/env python3
"""후쿠오카 연습 앱 아이콘 생성 (딥네이비 + 흰 십자가 + 하늘색 음표).

PIL 기본 도형만으로 그립니다. 외부 이미지/AI 생성 아님.
512 기준으로 그린 뒤 192로 줄입니다.
"""
from PIL import Image, ImageDraw

NAVY_TOP = (32, 64, 152)     # #204098
NAVY_BOTTOM = (20, 38, 96)   # #142660
WHITE = (255, 255, 255)
SKY = (125, 211, 252)        # #7dd3fc


def make(size, path):
    S = 4  # 512 기준 슈퍼샘플 배율 → 큰 캔버스에 그린 뒤 축소
    W = 512 * S
    img = Image.new("RGB", (W, W), NAVY_BOTTOM)
    d = ImageDraw.Draw(img)

    # 세로 그라데이션 (딥네이비)
    for y in range(W):
        t = y / (W - 1)
        r = round(NAVY_TOP[0] + (NAVY_BOTTOM[0] - NAVY_TOP[0]) * t)
        g = round(NAVY_TOP[1] + (NAVY_BOTTOM[1] - NAVY_TOP[1]) * t)
        b = round(NAVY_TOP[2] + (NAVY_BOTTOM[2] - NAVY_TOP[2]) * t)
        d.line([(0, y), (W, y)], fill=(r, g, b))

    def sc(v):
        return int(round(v * S))

    def box(x0, y0, x1, y1):
        return [sc(x0), sc(y0), sc(x1), sc(y1)]

    # --- 십자가 (흰색) ---
    # 세로 기둥
    d.rounded_rectangle(box(176, 108, 236, 388), radius=sc(12), fill=WHITE)
    # 가로 기둥
    d.rounded_rectangle(box(126, 166, 286, 226), radius=sc(12), fill=WHITE)

    # --- 음표 (하늘색) ---
    # 기둥
    d.rounded_rectangle(box(316, 146, 340, 348), radius=sc(12), fill=SKY)

    # 깃발 (부드러운 곡선)
    def bez(p0, p1, p2, n=40):
        pts = []
        for i in range(n + 1):
            t = i / n
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
            pts.append((sc(x), sc(y)))
        return pts

    upper = bez((336, 150), (424, 186), (398, 240))
    lower = bez((368, 232), (392, 194), (336, 190))
    d.polygon(upper + lower, fill=SKY)

    # 머리
    d.ellipse(box(270, 318, 352, 376), fill=SKY)

    img = img.resize((size, size), Image.LANCZOS)
    img.save(path, "PNG", optimize=True)
    print("saved", path, img.size)


if __name__ == "__main__":
    make(512, "icon-512.png")
    make(192, "icon-192.png")
