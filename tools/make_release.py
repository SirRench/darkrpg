# -*- coding: utf-8 -*-
"""Build release archives for DarkRPG (full + backup) from current game folder."""
import os, io, zipfile, sys, time, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
GAME = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
PLAN = os.path.join(os.environ['USERPROFILE'], '.opencode', 'plan')
REPO = os.path.join(os.environ['LOCALAPPDATA'], 'Temp', 'opencode', 'darkrpg-gh')
OUT = os.path.join(os.environ['LOCALAPPDATA'], 'Temp', 'opencode')
DATE = '2026-12-25'
FULL = os.path.join(OUT, 'DarkRPG_Forge_1.20.1_%s.zip' % DATE)
BACKUP = os.path.join(OUT, 'DarkRPG_Backup_%s.zip' % DATE)

EXCLUDE_DIRS = {'inventoryprofilesnext', 'jei/world', 'xaero'}

def add_file(z, src, arc):
    z.write(src, arc, compress_type=zipfile.ZIP_STORED)

def add_tree(z, src_root, arc_root, exclude=()):
    n = 0
    for dp, dn, fn in os.walk(src_root):
        rel = os.path.relpath(dp, src_root).replace('\\', '/')
        if rel == '.': rel = ''
        if any(rel == e or rel.startswith(e + '/') for e in exclude):
            dn[:] = []; continue
        for f in sorted(fn):
            p = os.path.join(dp, f)
            arc = (arc_root + '/' + (rel + '/' if rel else '') + f)
            add_file(z, p, arc)
            n += 1
    return n

def build():
    if os.path.exists(FULL): os.remove(FULL)
    cnt = 0
    t0 = time.time()
    with zipfile.ZipFile(FULL, 'w', allowZip64=True) as z:
        # README + docs + tools from repo (updated)
        for f in ['README.md']:
            add_file(z, os.path.join(REPO, f), f); cnt += 1
        cnt += add_tree(z, os.path.join(REPO, 'docs'), 'docs')
        cnt += add_tree(z, os.path.join(REPO, 'tools'), 'tools')
        # mods
        mods = os.path.join(GAME, 'mods')
        jars = sorted(f for f in os.listdir(mods) if f.endswith('.jar'))
        for f in jars:
            add_file(z, os.path.join(mods, f), 'mods/' + f); cnt += 1
        # config clean
        cnt += add_tree(z, os.path.join(GAME, 'config'), 'config', exclude=EXCLUDE_DIRS)
        cnt += add_tree(z, os.path.join(GAME, 'defaultconfigs'), 'defaultconfigs')
        cnt += add_tree(z, os.path.join(GAME, 'resourcepacks'), 'resourcepacks')
        add_file(z, os.path.join(GAME, 'options.txt'), 'options.txt'); cnt += 1
        # optional backup_mods if present
        bm = os.path.join(GAME, 'backup_mods')
        if os.path.isdir(bm):
            cnt += add_tree(z, bm, 'backup_mods')
    print('FULL', FULL, round(os.path.getsize(FULL)/1048576,1), 'MB files', cnt, 'time', round(time.time()-t0,1), flush=True)

if __name__ == '__main__':
    build()
