# taipu 回归锚

本文件记录太朴（确定性规范朴形）的三条回归底线。每次改动核心算子后，除单元测试全绿外，须逐条确认以下回归场景不破。

## R1 器不识朴：非规范类型不静默

**底线**：tuple、set、自定义对象等规范类型之外的结构，`canonical` 必须抛 `TaipuError` 现形，绝不静默转换。
**背景**：隐式转换（如 tuple 当 list、set 排序后当 list）会让不同调用方得到不同规范形，确定性哈希就此断链。
**回归校验**：`test_taipu.TestCanonical.test_reject_tuple / test_reject_set / test_reject_object_and_nonstr_key`。

## R2 非规范朴形拒绝重建

**底线**：`restore` 只认规范形——键未排序、带多余修饰、编码不符的文本一律抛 `TaipuError`，不替散漫之器擦屁股。
**背景**：若 `restore` 放行非规范形，规范形与非规范形在系统内并存，`digest` 判等会出现假差异。
**回归校验**：`test_taipu.TestRestore.test_reject_noncanonical_key_order / test_reject_garbage`。

## R3 复核现形：改值与丢键不静默

**底线**：`verify` 对篡改值、丢键两种失守都必须当场抛 `TaipuError`，绝不静默放行；检查顺序先整体规范形比对（丢键、结构性失守先现形），再重编码幂等校验。
**背景**：复核是太朴的保合之门——门若静默，规范形与实际结构的漂移将无声累积。
**回归校验**：`test_taipu.TestDigestAndVerify.test_verify_catches_value_tamper / test_verify_catches_missing_key`；`taipu_cli.py self` 断言6。
