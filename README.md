# taipu · 太朴

> 太玄数理谱 · 第三批 ｜ 元神种子 v1

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
太朴·未雕之朴（朴散则为器）

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环；占位转正待宗源逐批发令。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
| --- | --- |
| 朴散则为器 | 任意结构散作键序、修饰、编码各异的形态，逐字节比对断链 |
| 见素抱朴 | 收敛为唯一确定规范形（canonical form）：键排序、去修饰、确定性编码 |
| 器不识朴 | 规范类型之外（tuple/set/自定义对象）拒绝并现形报错，不做隐式转换 |
| 复归于朴 | `restore` 从规范形解析重建原结构，非规范形拒绝 |
| 大制不割 | `digest` 确定性哈希：同一朴跨机器、跨时刻必得同一摘要 |
| 保合无失 | `verify` 双检复核：重建一致＋重编码幂等，改值丢键当场现形 |

## 快速开始

```python
from taipu import canonical, restore, digest, verify

obj = {"仓": "taipu", "批": 3, "单": ["甲", "乙"]}
text = canonical(obj)          # '{"单":["甲","乙"],"批":3,"仓":"taipu"}'（键已排序）
assert restore(text) == obj    # 复归于朴：重建一致
assert digest(obj) == digest({"单": ["甲", "乙"], "批": 3, "仓": "taipu"})  # 键序无关摘要
verify(obj, text)              # 保合无失；篡改值或丢键则 TaipuError 现形
```

命令行：

```bash
python3 taipu_cli.py self   # 六项断言自检
python3 taipu_cli.py demo   # 规范朴形演示
```

## 六件套

- `taipu.py`：核心算子（`TaipuError` / `canonical` / `restore` / `digest` / `verify`）
- `test_taipu.py`：18 项单元测试
- `taipu_cli.py`：self 自检（6 断言）＋ demo 演示
- `examples/demo.py`：可独立运行的路径自举示例
- `tests/regression.md`：回归锚（R1–R3）
- `README.md`：本文件

## 保存价值与利用方案

- **保存价值**：确定性规范形是台账合并、审计溯源、跨机对账的公共底座——凡需「同一份数据在不同机器、不同时刻逐字一致」的场景都绕不开它。太朴把这一步从「各处自写 sorted(json.dumps(...))」收敛为带类型保真与复核现形的正式算子。
- **利用方案**：与 guinie（保合无失门禁）同谱——guinie 管合并复核，太朴供其底层的确定性哈希与规范形；共享大脑台账合并、锚定同步的变更比对可直接改用 `digest` 判等，消除 JSON 序列化键序抖动这一类假差异。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is taipu?**
taipu · 太朴 (taipu) — 太朴·未雕之朴（朴散则为器）. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
# 安装与使用见 README 快速开始节
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
