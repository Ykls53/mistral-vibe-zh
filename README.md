# Mistral Vibe CLI 简体中文汉化补丁 / Simplified Chinese Localization Patch

Mistral Vibe 3.2.9 CLI（Windows 版）的简体中文界面汉化补丁。界面文案覆盖率 **98.4%**。

A Simplified Chinese UI localization patch for the Mistral Vibe 3.2.9 CLI (Windows). UI string coverage: **98.4%**.

## 这是什么 / What is this

Vibe 3.2.9 的终端界面（TUI）是一个打包好的 Rust 二进制 `vibe/_bin/vibe-rs.exe`，官方没有中文界面、也没有 i18n 机制。本补丁基于官方开源仓库 [mistralai/mistral-vibe](https://github.com/mistralai/mistral-vibe)（tag `v3.2.9`，Apache-2.0）的 `vibe/cli-rust` 源码：提取全部界面字符串 → 翻译 → 回填源码 → 重新编译 Windows exe → 用脚本备份并替换原 exe。Python 侧 app-server 的字符串绝大多数是给模型的系统提示词与工具描述，翻译会改变模型行为，故不译。

The Vibe 3.2.9 terminal UI is a packaged Rust binary (`vibe/_bin/vibe-rs.exe`) with no Chinese UI and no i18n mechanism upstream. This patch is built from the official open-source repo [mistralai/mistral-vibe](https://github.com/mistralai/mistral-vibe) (tag `v3.2.9`, Apache-2.0), `vibe/cli-rust` source: strings extracted, translated, backfilled into the source, and recompiled for Windows; a script backs up and replaces the original exe. Python app-server strings are mostly model system prompts and tool descriptions; translating them would change model behavior, so they are left untouched.

## 覆盖率口径 / Coverage

按唯一字符串计：已译可见 2,475 条 + 更新说明（whats_new）175 条；未译可见 0 条；专有名词（品牌/模型名、vim 模式、单位等）保留英文 42 条并计入分母。覆盖率 = (2475+175)/(2475+175+42) = **98.4%**。详细对账见 [coverage.md](coverage.md)，原文→译文映射见 [strings.json](strings.json)（3,794 条）。

By unique strings: 2,475 translated UI strings + 175 release-notes (whats_new) entries; 0 untranslated visible strings; 42 proper nouns (brands/model names, vim modes, units) kept in English and counted in the denominator. Coverage = (2475+175)/(2475+175+42) = **98.4%**. See [coverage.md](coverage.md) for the full audit and [strings.json](strings.json) for the source→translation mapping (3,794 entries).

## 安装 / Install

前置：已用 uv 安装 mistral-vibe 3.2.9（`uv tool install mistral-vibe==3.2.9`）。

Prerequisite: mistral-vibe 3.2.9 installed via uv (`uv tool install mistral-vibe==3.2.9`).

```bat
python apply_patch.py
vibe --help
```

脚本自动定位 uv tool 环境中的 `vibe-rs.exe`，先备份为 `vibe-rs.exe.orig.bak`，再替换为汉化版并做哈希校验。`vibe --help` 应显示中文帮助。

The script locates `vibe-rs.exe` in your uv tool environment, backs it up as `vibe-rs.exe.orig.bak`, replaces it with the localized build, and verifies the hash. `vibe --help` should show Chinese help text.

## 还原 / Restore

```bat
python restore.py
```

从备份恢复原版 exe。/ Restores the original exe from the backup.

## 注意 / Notes

- **升级后需重打**：`uv tool upgrade` 或重装 mistral-vibe 会用原版覆盖汉化 exe，升级后重新运行 `python apply_patch.py` 即可（注意新版本界面字符串可能变化，本补丁针对 3.2.9）。
  **Re-apply after upgrading**: `uv tool upgrade` or reinstalling overwrites the localized exe with the original; re-run `python apply_patch.py` afterwards (this patch targets 3.2.9; newer versions may change UI strings).
- **已知缺口**：clap 等第三方库的内置文案（如 `Usage:`、`Commands:` 标题）仍为英文；Python app-server 偶发的英文错误信息未覆盖；思考级别/日志级别等配置值按原样显示。
  **Known gaps**: built-in strings from libraries such as clap (e.g. `Usage:`, `Commands:` headings) remain in English; occasional English error messages from the Python app-server are not covered; config values such as thinking/log levels are shown as-is.
- 仅 Windows x86_64。/ Windows x86_64 only.

## 构建方式 / Build

基于上游 tag `v3.2.9` 的 `vibe/cli-rust` 源码回填译文后，用 Rust `x86_64-pc-windows-gnullvm` 目标交叉编译（clang + lld 链接），PE 特征（子系统版本、DllCharacteristics）与官方 MSVC 构建对齐。汉化还修复了若干中文字符边界问题（按字节切片中文会 panic 的欢迎界面动画、图片占位符偏移等），详见 coverage.md。

Built from upstream tag `v3.2.9` `vibe/cli-rust` source with translations backfilled, cross-compiled with the Rust `x86_64-pc-windows-gnullvm` target (clang + lld), with PE characteristics aligned to the official MSVC build. The localization also fixes several CJK char-boundary issues (byte-slicing Chinese text in the welcome animation, image placeholder offsets, etc.); see coverage.md.

## 许可证 / License

上游 Mistral Vibe 为 Apache-2.0；本汉化补丁为其衍生作品，汉化部分同样采用 Apache-2.0。全文见 [LICENSE](LICENSE)。

Upstream Mistral Vibe is Apache-2.0; this localization is a derivative work and its localization parts are likewise Apache-2.0. See [LICENSE](LICENSE).
