# -*- coding: utf-8 -*-
"""taipu_cli · 太朴命令行：self 自检 + demo 演示。

用法：
    python3 taipu_cli.py self   # 六项断言自检
    python3 taipu_cli.py demo   # 规范朴形演示
"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import taipu
from taipu import TaipuError, canonical, digest, restore, verify


def run_self():
    """六项断言：全绿输出 PASS 汇总，任一失守当场现形。"""
    results = []

    # 断言1：键序无关性——键序不同的同一朴收敛为同一规范形
    c1 = canonical({"b": 2, "a": 1})
    c2 = canonical({"a": 1, "b": 2})
    assert c1 == c2 == '{"a":1,"b":2}', f"键序无关性失守: {c1} vs {c2}"
    results.append("键序无关 ok")

    # 断言2：类型保真——int 1 与 float 1.0 规范形不同
    assert canonical(1) == "1" and canonical(1.0) == "1.0" and canonical(1) != canonical(1.0), "类型保真失守"
    results.append("类型保真 ok")

    # 断言3：器不识朴——tuple 拒绝现形
    try:
        canonical((1, 2))
        raise AssertionError("tuple 未被拒绝")
    except TaipuError:
        results.append("器不识朴 ok")

    # 断言4：往返重建一致
    obj = {"名": "太朴", "表": [1, 2.5, None, True], "嵌": {"y": 1, "x": 2}}
    assert restore(canonical(obj)) == obj, "往返重建失守"
    results.append("往返重建 ok")

    # 断言5：摘要确定性——键序不同摘要必同
    assert digest({"a": 1, "b": 2}) == digest({"b": 2, "a": 1}), "摘要确定性失守"
    results.append("摘要确定性 ok")

    # 断言6：复核现形——篡改值与丢键均被 verify 拦下
    text = canonical({"a": 1, "b": 2})
    caught = 0
    for bad in (text.replace('"b":2', '"b":3'), text.replace(',"b":2', '')):
        try:
            verify({"a": 1, "b": 2}, bad)
        except TaipuError:
            caught += 1
    assert caught == 2, f"复核现形失守: 拦下 {caught}/2"
    results.append("复核现形 ok")

    for r in results:
        print(f"  [PASS] {r}")
    print(f"self: 6/6 断言全绿")


def run_demo():
    record = {
        "单号": "TP-20261201-001",
        "金额": 99.5,
        "明细": [{"项": "朴形收敛", "量": 1}, {"项": "确定性哈希", "量": 2}],
        "备注": None,
    }
    print("原结构（键序散漫之朴）:")
    print(" ", json.dumps(record, ensure_ascii=False, sort_keys=False))
    text = canonical(record)
    print("规范形:")
    print(" ", text)
    print("摘要:", digest(record))
    print("复核:", "保合无失" if verify(record, text) else "失守")
    tampered = text.replace('"金额":99.5', '"金额":9.5')
    print("篡改金额后复核:")
    try:
        verify(record, tampered)
    except TaipuError as e:
        print("  现形 →", e)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "self"
    if mode == "self":
        run_self()
    elif mode == "demo":
        run_demo()
    else:
        print(__doc__)
        sys.exit(1)
