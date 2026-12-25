# -*- coding: utf-8 -*-
"""Place visible armor-stand markers at camp trader spawn spots until the trader appears."""
import os, io, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

GAME = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
FN = os.path.join(GAME, 'config', 'paxi', 'datapacks', 'darkrpg-core', 'data', 'darkrpg', 'functions')

# id, display name, flag, x, z  (coords relative to darkrpg_camp marker)
SPOTS = [
    ('smith', 'Кузнец Гром', 'smith', 6, 0),
    ('healer', 'Лекарь Мила', 'healer', -6, 0),
    ('stable', 'Конюх Добрыня', 'stable', 0, -6),
    ('banker', 'Банкир', 'banker', -6, -6),
    ('scribe', 'Писарь Ян', 'scribe', 0, 6),
    ('alchemist', 'Зельевар', 'alchemist', 6, 6),
    ('cook', 'Повар', 'cook', -6, 6),
    ('dragonkeeper', 'Драконовод', 'dragonkeeper', -8, 0),
    ('trainer', 'Наставник боя', 'trainer', 0, -8),
    ('buyer', 'Скупщик Варфоломей', 'buyer', 6, -6),
]

def rw(rel, text):
    p = os.path.join(FN, rel)
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('WROTE', rel, len(text))

# ---------- markers.mcfunction ----------
lines = ['# Placeholder armor stands at trader spots until the trader is unlocked; clean up after.']
for tid, name, flag, x, z in SPOTS:
    tag = 'darkrpg_trader_stand_' + tid
    name_json = '{"text":"\\u041c\\u0435\\u0441\\u0442\\u043e: ' + name + '","color":"gold"}'
    lines.append(
        'execute positioned ~%d ~ ~%d if score #%s darkrpg.camp matches 0 unless entity @e[tag=%s,distance=..2] '
        'run summon minecraft:armor_stand ~ ~ ~ {Tags:["darkrpg_trader_stand","%s"],NoGravity:1b,Invulnerable:1b,'
        'CustomNameVisible:1b,CustomName:\'%s\'}' % (x, z, flag, tag, tag, name_json))
    lines.append(
        'execute positioned ~%d ~ ~%d if score #%s darkrpg.camp matches 1 run kill @e[tag=%s,distance=..2]'
        % (x, z, flag, tag))
rw('services/markers.mcfunction', '\n'.join(lines) + '\n')

# ---------- tick.mcfunction: call markers ----------
tp = os.path.join(FN, 'services', 'tick.mcfunction')
t = io.open(tp, encoding='utf-8').read()
if 'services/markers' not in t:
    t = t.rstrip('\n') + '\nfunction darkrpg:services/markers\n'
    rw('services/tick.mcfunction', t)

# ---------- spawn functions: remove the stand right before the trader appears ----------
def patch_spawn(rel, tid, x, z):
    p = os.path.join(FN, rel)
    s = io.open(p, encoding='utf-8').read()
    line = 'execute positioned ~%d ~ ~%d run kill @e[tag=darkrpg_trader_stand_%s,distance=..2]' % (x, z, tid)
    if 'darkrpg_trader_stand_' + tid not in s:
        s = line + '\n' + s
        rw(rel, s)

for tid, name, flag, x, z in SPOTS:
    if tid == 'buyer':
        patch_spawn('buyer/spawn_villager.mcfunction', tid, x, z)
    else:
        patch_spawn('services/spawn_%s.mcfunction' % tid, tid, x, z)

print('MARKERS:', [(s[0], s[3], s[4]) for s in SPOTS])
