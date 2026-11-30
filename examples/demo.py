# -*- coding: utf-8 -*-
"""太朴示例：从散漫之朴到确定规范形，再到篡改现形。

直接运行：python3 examples/demo.py
"""

import json
import os
import sys

# 路径自举：使本文件可从任意工作目录直接运行
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from taipu import TaipuError, canonical, digest, restore, verify


def main():
    print("== 太朴 · 确定性规范朴形演示 ==\n")

    # 1. 同一朴，两种键序散漫之器
    a = {"仓": "taipu", "批": 3, "单": ["甲", "乙"]}
    b = {"单": ["甲", "乙"], "批": 3, "仓": "taipu"}
    print("两种键序的同一结构，规范形是否一致：", canonical(a) == canonical(b))
    print("规范形:", canonical(a))
    print("摘要:  ", digest(a))
    print()

    # 2. 往返重建
    text = canonical(a)
    print("重建一致：", restore(text) == a)
    print()

    # 3. 复核保合无失
    print("复核原文：", "保合无失" if verify(a, text) else "失守")

    # 4. 篡改现形
    tampered = text.replace('"批":3', '"批":4')
    print("篡改「批」后复核：")
    try:
        verify(a, tampered)
    except TaipuError as e:
        print("  现形 →", e)

    # 5. 丢键现形
    dropped = text.replace(',"单":["甲","乙"]', "")
    print("丢「单」键后复核：")
    try:
        verify(a, dropped)
    except TaipuError as e:
        print("  现形 →", e)


if __name__ == "__main__":
    main()
