# Vibe CLI 3.2.9 汉化覆盖率报告（补漏轮后）

## 关键发现

Vibe 3.2.9 的 TUI 界面不在 Python 包里：`vibe` 命令只是启动器，exec 打包的 Rust 二进制
`vibe/_bin/vibe-rs(.exe)`。Python 侧是 app-server，其字符串绝大多数是给模型的
系统提示词/工具描述，翻译会改变模型行为，不译。界面汉化走官方开源仓库
github.com/mistralai/mistral-vibe 的 `vibe/cli-rust` 源码（tag v3.2.9）：
提取字符串 → 翻译 → 回填源码 → 交叉编译 Windows exe → apply_patch.py 备份并替换原 exe。

## 覆盖率复算（检查员 B 口径，唯一字符串）

第一轮宣称的 98.2% 分母漏了漏提取的可见英文，B 复算为 86.7–88.3%。补漏轮把
B 清单 279 条漏提取 + 7 条映射内漏译全部补齐后：

| 项 | 数 | 说明 |
|---|---|---|
| 已译且用户可见 | 2441 | 2155（B 核定）+ 279（漏提取补译）+ 7（D 类补译） |
| 未译但用户可见 | 0 | B 清单逐条对账清零（354 处位置全部回填/手工处理） |
| 专有名词保留英文 | 46 | B part1 C 类：品牌/模型名、vim 模式、单位、法语彩蛋、脱敏标记等 |
| 覆盖率（保留英文计入分母） | 2441/(2441+46) = **98.2%** | 达 98% 目标 |
| 覆盖率（保留英文不计入分母） | 2441/2441 = 100% | |

另有 B 清单外顺手修复不计入上表：ui/rail/chips.rs 的 agent/task 名词（→个智能体/个任务）、
mcp/add_args.rs 内部结构体 doc 注释 6 条（不进界面）。

## 补漏轮做法

- 译文按 review-B 第一至五节建议译文，术语按 review-A 术语表校正（提供方→提供商、
  账号→账户、token 不译、命令/键名保留）；全部并入 strings.json（3472 → 3780 条，
  含同原文不同语境译文分条记录）。
- 回填走 work/apply_supplement.py：在已译源码树上按「文件:行」定位替换，单字词
  绝不全局替换（防协议串误伤）；354 处位置对账：字面量/doc/跨行续行命中 347、
  手工处理 7（usage_limit 显示句与 monthly/weekly 显示词分离，服务器匹配串未动）。
- 风险项修复：usage_limit.rs 标题剥离改中文/英文双匹配；3 处复数残留
  （客户端{plural}、项设置{plural}、{unit}{plural}前更新）及 chips counted 的
  {noun}{plural}、storage_rows 的 {what}s 全部去掉加 s 逻辑；plural 名词参数
  （session/item/folder/entry/tool 等）已译为中文量词形；cli.rs:71 doc 注释补回填；
  vibe --help 的 about/after_help 已译；worktree_exit 自匹配串 starts_with 同步改中文。
- 切勿翻译清单（review-B 第六节）未动：usage_limit 服务器匹配串、协议键名、
  给模型提示词、遥测分桶、LaTeX 命令等。
- 占位符全量校验：3780 条中仅 3 条已知复数格式串不一致（源码层手工处理），其余一致。

## 未译原因（分母外）

1. 协议/键名/标识符：JSON-RPC 字段、配置键、命令名、服务器文本匹配串，翻译即断功能。
2. 测试字符串：不进 exe 界面。
3. 格式骨架：纯占位符拼接，无自然语言。
4. 专有名词/快捷键/vim 模式名：46 条保留英文（已计入上表分母）。
5. Python app-server 侧提示词与工具描述：给模型看的，不译；其 exception 英文
   错误信息未覆盖，属已知缺口（B 亦未计入分母）。

## 交付物

- strings.json：原文→译文映射 3780 条（含出处文件；备份 strings.json.bak-B 为补漏前）
- vibe-rs-zh.exe：汉化版 Windows 二进制（交叉编译 x86_64-pc-windows-gnu，release，strip）
  SHA256：3c27b74ee19a0b88424837c1eb54f71277eb331062c738912733cea6d2bc68ca（30,246,912 字节）
- apply_patch.py：测试机上运行，备份原 exe 为 vibe-rs.exe.orig.bak 后替换，哈希校验
- restore.py：从备份还原原版
- work/cli-rust-zh/：回填译文后的完整源码树（可复现构建）
- work/apply_to_source.py：第一轮 strings.json → 源码回填脚本
- work/apply_supplement.py：补漏轮增量回填脚本（解析 review-B 清单按位置回填，可重复跑）

## 验证

- B 清单 279+7 条逐条对账：354 处位置全部命中或手工处理，0 未命中；
  多词文案残留扫描（非测试源码）为零。
- cargo build --release --target x86_64-pc-windows-gnu 编译通过，strip 后
  中文串抽查在位（见回执）。
- apply_patch.py/restore.py 在 VM 假目标目录试跑通过（备份→替换→哈希→还原）。
- 未在测试机实机运行验证（按任务边界，应用由维护者执行）。

## 终修轮后（2026-12-25，终检报告 review-final.md 全修）

终检判定暂不可交付，终修轮按建议顺序全修：

1. 功能性缺陷清零：`interrupted` 译者注释去掉（源码三处+映射，monthly/weekly 映射注释一并清）；
   三处匹配键恢复英文（grouping.rs skill/subagent/worktree 键、update_notifier 匹配
   uv/brew 输出词 Downloading/Downloaded/Updated/Fetching/Upgrading/Pouring/Installing、
   worktree.rs 匹配服务端 Created/Reused）。
2. 源码残留可见英文 30 条全补译（状态/标签/计数名词/兜底词/错误 context/[Pasted N characters]），
   专有名词建议改译 4 条已改（PRs/MRs/PRs/MRs 去 s、ctx→上下文）。
3. review-A 63 条修正：先修空格瑕疵（新建 钩子/钩子s 等 24 条映射修正），再旧译→新译
   回填源码（76 对中 64 对命中替换，其余为已生效或转义形态后手工补齐）；
   上次没进 exe 的原因是 A 只改 strings.json、未回填源码未重编。
   回填误伤一处代码标识符 `let ctx` 已恢复，编译通过。
4. whats_new 71 个版本说明全译（169 bullet，含 3.0.0 引言等非 bullet 行），
   译文在 work/whats_new-zh/，已替换进 work/whats_new/ 供 build.rs 嵌入；
   原文备份 work/whats_new-orig/。
5. 中等问题 4 条已修：open→开启中、两条 [y/N] 尾空格补回、resets 前导空格（映射层）。

### 覆盖率复算（终检口径，含 whats_new）

| 项 | 数 |
|---|---|
| 已译可见（常规界面） | 2441 + 30（残留补译）+ 4（专名改译）= 2475 |
| 已译 whats_new | 168 bullet + 7 非 bullet 行 = 175 |
| 未译可见 | 0 |
| 专有名词保留英文 | 46 − 4 = 42 |
| 覆盖率（保留计入分母，含 whats_new） | (2475+175)/(2475+175+42) = 2650/2692 = **98.4%** |
| 覆盖率（不含 whats_new） | 2475/(2475+42) = 98.3% |

### 新 exe 与抽查

- vibe-rs-zh.exe：30,249,472 字节，SHA256
  `b37a6b4244adf5bda3660c8c93bb56870f18e14999b33b2370403fbe8ed7a459`
  （cargo build --release --target x86_64-pc-windows-gnu 通过，2 个既有 warning，strip 后）
- exe 抽查：旧译文残留 0（新建 hook/被遮蔽/无法分支/暂存板/新建 钩子/钩子s/打开中/
  PRs/MRs/[Pasted N characters]/interrupted 注释均不在 exe）；新译文在位
  （新建钩子/被覆盖/无法创建分支/草稿本/开启中/PR/MR/上下文）；
  whats_new 英文 bullet 残留 0/168，中文 bullet 在位 166/166（>10 字符口径）。
- apply_patch.py/restore.py 假目标试跑通过（备份→替换→哈希→还原原内容）。
- strings.json 现 3794 条（终修前备份 strings.json.bak-final）。
- 存疑类未动（终检第三节）：思考级别/技能范围/日志级别/日期缩写等配置值原样显示，
  需显示映射层，未计入分母；clap 等库文案、Python app-server 英文错误为已知缺口。

### 静默退出诊断与重编（2026-12-25 晚）

- 测试机实测旧汉化 exe（mingw windows-gnu，30,249,472 字节，
  SHA256 b37a6b42…）静默退出：--help 退出码 0 无输出，--version/-p 退出码 255；
  已还原原版恢复正常。
- VM 诊断：旧 exe 在 wine 9.0 下 --help/--version 完全正常（中文帮助完整输出），
  strip 前后可加载段逐段哈希一致、重定位表一致、入口/CRT/TLS 正常，
  导入 DLL 全为系统库。结论：exe 本身无损坏，问题在 mingw 构建产物与
  真实 Windows 环境的兼容性（wine 无法复现）；与原版 MSVC 构建的
  PE 差异：子系统版本 5.02 vs 6.0、DllCharacteristics 0x0160 vs 0x8160
  （缺 GUARD_CF）、msvcrt 旧 CRT vs UCRT。
- 修复：改用 x86_64-pc-windows-gnullvm 目标重编（clang 23 + lld，
  CC=clang、链接器包装脚本把 triple 映射为 x86_64-pc-windows-gnu 并 -fuse-ld=lld），
  strip 后新 exe 27,957,760 字节，
  SHA256 `86ec8099154db999aa4b6e4f1bd9eb82e069e1094f79f354da132d74d5e0d29f`。
  PE 特征已与原版对齐：子系统 6.0、DllCharacteristics 0x8160、Windows CUI。
- 验证：wine 下 --help 输出中文帮助、--version 输出 vibe 3.2.9，退出码均为 0。
  旧 gnu 版备份在 work/tmpdiag/vibe-rs-zh-gnu-old.exe。
- 待实机确认；若仍静默，备选路线：测试机本地 cargo build（MSVC）
  或 GitHub Actions windows 构建。

### 中文字符边界 panic 修复（2026-12-25 晚）

- 实机 panic：welcome.rs:19 按字节切中文欢迎语（`&WELCOME_TEXT[..1]`
  切进「欢」中间）。修复：打字动画与高亮区间全改字符计数
  （HIGHLIGHT 11..23 字节 → 5..17 字符，正好框住 Mistral Vibe），
  切片走 char_indices 边界，盒宽改 unicode 显示宽度；
  wizard/mod.rs 的 len() 两处改 chars().count()。
- 全量排查同类问题：两名审计员分片扫全部源码，候选 1022 处
  （A 区 817 + B 区 205，报告 byte-audit-A.md / byte-audit-B.md），
  确认会 panic 的危险处 0；存疑 9 处全修：
  image_placeholders.rs 固定偏移 8→PREFIX.len()（[图片 # 是 9 字节，
  原先占位符识别恒失效）、loops/form.rs `每 `/`every ` 改 strip_prefix
  （原分支死代码）、wizard input 与 paste_path 光标入口钳字符边界、
  options 警告行列宽改显示宽度。
- 重编：x86_64-pc-windows-gnullvm，CC 用 clang-mingw 包装
  （clang --target=x86_64-pc-windows-gnu --sysroot=/usr/x86_64-w64-mingw32，
  在 work/tmpdiag/bin/；mingw gcc 编 C 会缺 pthread 符号、裸 clang 缺头文件），
  链接器仍 x86_64-w64-mingw32-clang（lld）。strip 后 exe 28,005,888 字节，
  SHA256 `8ddfb0a1944c3c22f4c7f2b07c255f2424ab19a03eb10bd5554fe1376abf8e27`，
  PE 子系统 6.0、DllCharacteristics 0x8160 与原版对齐。
- 验证：wine64 --version 输出 vibe 3.2.9、--help 中文帮助，退出码 0；
  welcome 切片逻辑抽小测试全帧（0..28）通过、高亮段恒为 Mistral Vibe；
  wine 伪终端 --setup 因缺 uv/app-server 未能进到 welcome 界面，
  界面实机验证待装机后确认。
