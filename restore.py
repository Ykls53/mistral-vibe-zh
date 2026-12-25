#!/usr/bin/env python3
"""还原 Vibe CLI 原版 vibe-rs.exe（从 apply_patch.py 的备份恢复）。"""
import hashlib, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apply_patch import find_target, sha256

def main():
    target = find_target()
    if not target:
        sys.exit('找不到 vibe-rs.exe')
    backup = target + '.orig.bak'
    if not os.path.exists(backup):
        sys.exit(f'找不到备份：{backup}（未应用过汉化或备份被删；可用 uv tool install --force mistral-vibe==3.2.9 重装原版）')
    shutil.copy2(backup, target)
    ok = sha256(target) == sha256(backup)
    print('已还原原版：', target, '哈希校验：', '通过' if ok else '失败！')
    if not ok:
        sys.exit(1)

if __name__ == '__main__':
    main()
