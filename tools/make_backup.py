# -*- coding: utf-8 -*-
import os, sys, zipfile, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
DESK = os.path.join(os.environ['USERPROFILE'], 'Desktop')
OUT = os.path.join(DESK, 'DarkRPG_Backup_2026-12-20.zip')
TMP = OUT + '.tmp'

shutil.copyfile(os.path.join(ROOT, 'README_DarkRPG.md'), os.path.join(DESK, 'DarkRPG_README.md'))

def files_in(rel):
    base = os.path.join(ROOT, rel)
    for d, _, fs in os.walk(base):
        for f in sorted(fs):
            p = os.path.join(d, f)
            yield os.path.relpath(p, ROOT).replace('\\', '/'), p

entries = [('README_DarkRPG.md', os.path.join(ROOT, 'README_DarkRPG.md')),
           ('options.txt', os.path.join(ROOT, 'options.txt'))]
for rel in ['backup_mods', 'config', 'resourcepacks/DarkRPG_RU']:
    entries.extend(files_in(rel))
entries = sorted(set(entries), key=lambda x: x[0])

with zipfile.ZipFile(TMP, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for arc, p in entries:
        z.write(p, arc)
os.replace(TMP, OUT)
z = zipfile.ZipFile(OUT)
bad = z.testzip()
print('entries', len(z.namelist()), 'size MB', round(os.path.getsize(OUT) / 1048576, 1), 'testzip', bad)
# quick presence checks
names = set(z.namelist())
for n in ['config/paxi/datapacks/darkrpg-core/data/darkrpg/functions/capitals/center_east.mcfunction',
          'config/paxi/datapacks/darkrpg-core/data/darkrpg/functions/capitals/city_east.mcfunction']:
    print(n.split('/')[-1], n in names)
print('banker in backup:', b'darkrpg_cap_npc_banker' in z.read('config/paxi/datapacks/darkrpg-core/data/darkrpg/functions/capitals/city_north.mcfunction'))
