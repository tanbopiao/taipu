# -*- coding: utf-8 -*-
"""taipu 测试：规范朴形、确定性哈希与复核现形。"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import taipu
from taipu import TaipuError, canonical, digest, restore, verify


class TestCanonical(unittest.TestCase):
    def test_null_bool(self):
        self.assertEqual(canonical(None), "null")
        self.assertEqual(canonical(True), "true")
        self.assertEqual(canonical(False), "false")

    def test_int(self):
        self.assertEqual(canonical(42), "42")
        self.assertEqual(canonical(-7), "-7")
        self.assertEqual(canonical(0), "0")

    def test_float_type_fidelity(self):
        self.assertEqual(canonical(1.5), "1.5")
        self.assertNotEqual(canonical(1), canonical(1.0))  # 类型保真：int 与 float 不混同

    def test_str_escape(self):
        self.assertEqual(canonical("太朴"), '"太朴"')
        self.assertEqual(canonical('say "hi"'), '"say \\"hi\\""')

    def test_dict_key_sorting(self):
        self.assertEqual(canonical({"b": 1, "a": 2}), '{"a":2,"b":1}')

    def test_nested_dict_recursive_sorting(self):
        obj = {"z": {"d": 1, "c": 2}, "a": 3}
        self.assertEqual(canonical(obj), '{"a":3,"z":{"c":2,"d":1}}')

    def test_list_order_preserved(self):
        self.assertEqual(canonical([3, 1, 2]), "[3,1,2]")
        self.assertNotEqual(canonical([1, 2]), canonical([2, 1]))

    def test_reject_tuple(self):
        with self.assertRaises(TaipuError):
            canonical((1, 2))  # 器不识朴：tuple 拒绝，不静默转换

    def test_reject_set(self):
        with self.assertRaises(TaipuError):
            canonical({1, 2})

    def test_reject_object_and_nonstr_key(self):
        with self.assertRaises(TaipuError):
            canonical(object())
        with self.assertRaises(TaipuError):
            canonical({1: "a"})


class TestRestore(unittest.TestCase):
    def test_roundtrip(self):
        obj = {"b": [1, 2.5, None, True], "a": "太朴"}
        self.assertEqual(restore(canonical(obj)), obj)

    def test_reject_noncanonical_key_order(self):
        with self.assertRaises(TaipuError):
            restore('{"b":1,"a":2}')  # 键未排序，非规范形，拒绝重建

    def test_reject_garbage(self):
        with self.assertRaises(TaipuError):
            restore("不是规范形")


class TestDigestAndVerify(unittest.TestCase):
    def test_digest_deterministic_across_key_order(self):
        d1 = digest({"a": 1, "b": 2})
        d2 = digest({"b": 2, "a": 1})
        self.assertEqual(d1, d2)  # 键序不同的同一朴，摘要必同
        self.assertEqual(len(d1), 64)

    def test_digest_distinguishes_content(self):
        self.assertNotEqual(digest({"a": 1}), digest({"a": 2}))

    def test_verify_pass(self):
        obj = {"name": "太朴", "vals": [1, 2, 3]}
        text = canonical(obj)
        self.assertTrue(verify(obj, text))

    def test_verify_catches_value_tamper(self):
        obj = {"a": 1, "b": 2}
        text = canonical(obj)
        tampered = text.replace('"b":2', '"b":3')  # 篡改值
        with self.assertRaises(TaipuError):
            verify(obj, tampered)  # 现形，绝不静默

    def test_verify_catches_missing_key(self):
        obj = {"a": 1, "b": 2}
        text = canonical(obj)
        broken = text.replace(',"b":2', '')  # 丢键
        with self.assertRaises(TaipuError):
            verify(obj, broken)  # 丢键现形


if __name__ == "__main__":
    unittest.main()
