#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""생활 일본어 15문장 음성 생성 (gTTS ja → audio/p25.mp3 … p39.mp3).
기존 회화 음성(audio/p01.mp3~p24.mp3)과 같은 방식(gTTS lang='ja', 64kbps mp3)입니다.
"""
import time
from gtts import gTTS

PHRASES = [
    ("p25", "メニューを見せていただけますか。"),
    ("p26", "おすすめはどれですか。"),
    ("p27", "水をいただけますか。"),
    ("p28", "辛さは控えめにしてください。"),
    ("p29", "袋をいただけますか。"),
    ("p30", "温めていただけますか。"),
    ("p31", "お会計をお願いします。"),
    ("p32", "カードは使えますか。"),
    ("p33", "レシートをお願いします。"),
    ("p34", "トイレはどこですか。"),
    ("p35", "駅へはどうやって行けばいいですか。"),
    ("p36", "ここで写真を撮ってもいいですか。"),
    ("p37", "風邪薬はありますか。"),
    ("p38", "アレルギーがあります。"),
    ("p39", "本当にありがとうございます。"),
]

for pid, text in PHRASES:
    out = f"audio/{pid}.mp3"
    for attempt in range(3):
        try:
            gTTS(text, lang="ja").save(out)
            print(f"{pid}.mp3  <- {text}")
            break
        except Exception as e:  # 네트워크 일시 오류 재시도
            print(f"{pid} retry {attempt+1}: {e}")
            time.sleep(2)
    else:
        raise SystemExit(f"failed: {pid}")
    time.sleep(1)
print("done")
