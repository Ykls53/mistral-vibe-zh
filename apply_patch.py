#!/usr/bin/env python3
"""在 Windows 电脑上应用 Vibe CLI 汉化：备份原 vibe-rs.exe，换上汉化版。
用法：python apply_patch.py [汉化exe路径]（默认同目录 vibe-rs-zh.exe）"""
import hashlib, os, shutil, subprocess, sys, glob

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def find_target():
    # uv tool 环境：%APPDATA%\uv\tools\mistral-vibe\Lib\site-packages\vibe\_bin\vibe-rs.exe
    pats = [
        os.path.expandvars(r'%APPDATA%\uv\tools\mistral-vibe\Lib\site-packages\vibe\_bin\vibe-rs.exe'),
        os.path.expandvars(r'%LOCALAPPDATA%\uv\tools\mistral-vibe\Lib\site-packages\vibe\_bin\vibe-rs.exe'),
        os.path.expanduser(r'~\.local\share\uv\tools\mistral-vibe\Lib\site-packages\vibe\_bin\vibe-rs.exe'),
    ]
    for p in pats:
        if os.path.exists(p):
            return p
    # 兜底：问 python 找 vibe 包
    try:
        out = subprocess.check_output(
            [sys.executable, '-c', 'import vibe,os;print(os.path.dirname(vibe.__file__))'],
            text=True).strip()
        p = os.path.join(out, '_bin', 'vibe-rs.exe')
        if os.path.exists(p):
            return p
    except Exception:
        pass
    hits = glob.glob(os.path.expandvars(r'%APPDATA%\uv\tools\*\Lib\site-packages\vibe\_bin\vibe-rs.exe'))
    return hits[0] if hits else None

def main():
    zh_exe = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'vibe-rs-zh.exe')
    if not os.path.exists(zh_exe):
        sys.exit(f'找不到汉化 exe：{zh_exe}')
    target = find_target()
    if not target:
        sys.exit('找不到已安装的 vibe-rs.exe（uv tool 环境），请确认 mistral-vibe 已安装')
    print('目标：', target)
    backup = target + '.orig.bak'
    if os.path.exists(backup):
        print('备份已存在，跳过备份：', backup)
    else:
        shutil.copy2(target, backup)
        print('已备份原版：', backup, sha256(backup)[:16])
    shutil.copy2(zh_exe, target)
    ok = sha256(target) == sha256(zh_exe)
    print('替换完成，哈希校验：', '通过' if ok else '失败！')
    if not ok:
        sys.exit(1)
    print('运行 vibe --help 应显示中文帮助。还原：python restore.py')

if __name__ == '__main__':
    main()
