# -*- coding: utf-8 -*-
"""taipu · 太朴 —— 确定性规范朴形（canonical serialization）

「朴散则为器，见素抱朴。」——《道德经》第二十八章 / 第十九章

任意结构（朴）一旦散作各类器（dict/list/各语言对象），同一份朴可以长成
千姿百态的器：键序不同、修饰不同、编码不同，逐字节比对就断了链。

太朴的职责：把任意规范类型结构收敛为唯一的确定规范形（canonical form）——
键排序、去修饰、确定性编码；规范形可重建、可哈希、可复核。
规范形一旦落纸，改一个值、丢一个键，复核时当场现形，绝不静默。

定名语义：
- 朴：未被修饰的本然结构（dict/list/str/int/float/bool/None）。
- 器：朴散之后的形态。器不识朴——规范类型之外的类型（tuple/set/自定义对象）
      一律拒绝并现形报错，不做隐式转换。
- 规范形：同一朴的唯一确定文本形态。
- 复核（verify）：重建一致 + 重编码幂等，双检保合无失。
"""

import hashlib
import json

__version__ = "0.1.0"


class TaipuError(Exception):
    """太朴之误：器不识朴、非规范朴形、复核现形，皆由此报。"""


# 规范类型之列（朴之所属）
_CANONICAL_SCALARS = (type(None), bool, int, float, str)


def _encode_str(s):
    """字符串规范编码：JSON 引号转义，非 ASCII 保留原字（UTF-8 确定性）。"""
    return json.dumps(s, ensure_ascii=False)


def _encode_number(obj):
    """数值规范编码：int 十进制；float 用最短往返表示，类型保真不与 int 混同。"""
    if isinstance(obj, bool):
        raise TaipuError("器不识朴：bool 须走布尔通道，不入数值通道")
    if isinstance(obj, int):
        return str(obj)
    if isinstance(obj, float):
        if obj != obj or obj in (float("inf"), float("-inf")):
            raise TaipuError("器不识朴：NaN 与无穷不在朴形之列，无确定文本形")
        return repr(obj)
    raise TaipuError(f"器不识朴：类型 {type(obj).__name__} 不在朴形之列")


def canonical(obj):
    """任意规范结构 → 确定规范形文本。

    - dict：键按规范编码后排序，递归收敛；
    - list：保序，递归收敛；
    - 标量：确定性编码；
    - 其余类型：器不识朴，当场现形。
    """
    if obj is None:
        return "null"
    if isinstance(obj, bool):
        return "true" if obj else "false"
    if isinstance(obj, (int, float)):
        return _encode_number(obj)
    if isinstance(obj, str):
        return _encode_str(obj)
    if isinstance(obj, dict):
        items = []
        for k, v in obj.items():
            if not isinstance(k, str):
                raise TaipuError(f"器不识朴：键须为字符串，遇 {type(k).__name__}")
            items.append((_encode_str(k), canonical(v)))
        items.sort(key=lambda pair: pair[0])
        return "{" + ",".join(f"{k}:{v}" for k, v in items) + "}"
    if isinstance(obj, list):
        return "[" + ",".join(canonical(v) for v in obj) + "]"
    raise TaipuError(f"器不识朴：类型 {type(obj).__name__} 不在朴形之列")


def restore(text):
    """从规范形文本解析重建原结构。

    非规范朴形（键未排序、有多余修饰、编码不符）拒绝重建并现形——
    太朴只认规范形，不替散漫之器擦屁股。
    """
    if not isinstance(text, str):
        raise TaipuError("器不识朴：规范形须为文本")
    try:
        obj = json.loads(text)
    except (json.JSONDecodeError, ValueError) as e:
        raise TaipuError(f"非规范朴形：解析失败（{e}）") from None
    try:
        recanonical = canonical(obj)
    except TaipuError:
        raise TaipuError("非规范朴形：解析结果不在朴形之列") from None
    if recanonical != text:
        raise TaipuError(
            "非规范朴形：文本与规范形不符（键序、修饰或编码有出入）"
        )
    return obj


def digest(obj):
    """规范形哈希：同一朴必得同一摘要，跨机器、跨时刻确定一致。"""
    return hashlib.sha256(canonical(obj).encode("utf-8")).hexdigest()


def verify(obj, text):
    """复核：规范形 text 是否真是结构 obj 的本然之朴。

    双检保合无失：
    1. 重建一致——restore(text) 与 canonical(obj) 逐字相同（改值、丢键当场现形）；
    2. 重编码幂等——canonical(restore(text)) 与 text 逐字相同（规范形自洽）。
    通过返回 True；任一失守抛 TaipuError，绝不静默。
    """
    expected = canonical(obj)
    if expected != text:
        raise TaipuError("复核现形：规范形与结构不符（有改值或丢键）")
    restored = restore(text)
    if canonical(restored) != text:
        raise TaipuError("复核现形：重编码不幂等，规范形断链")
    return True
