# -*- coding: utf-8 -*-
import os, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
FN = os.path.join(ROOT, 'config', 'paxi', 'datapacks', 'darkrpg-core', 'data', 'darkrpg', 'functions', 'capitals')

CITIES = {
    'north': ('Северовенец', 'blue'),
    'east': ('Вольноград', 'gold'),
    'west': ('Древлелес', 'green'),
}

BANKER_RECIPES = ','.join(
    '{buy:{id:"coinsje:%s",Count:%db},sell:{id:"coinsje:%s",Count:%db},uses:0,maxUses:99999,xp:0,specialPrice:0,priceMultiplier:0.0f,demand:0,rewardExp:0b}' % (b, bc, s, sc)
    for b, bc, s, sc in [
        ('copper_coin', 9, 'iron_coin', 1),
        ('iron_coin', 9, 'gold_coin', 1),
        ('iron_coin', 1, 'copper_coin', 9),
        ('gold_coin', 1, 'iron_coin', 9),
    ]
)

def banker_line():
    return ('summon minecraft:villager ~ ~ ~-5 {VillagerData:{profession:"minecraft:librarian",level:2,type:"minecraft:plains"},'
            'Xp:1,Tags:["darkrpg_cap_npc_banker","darkrpg_cap_trader"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,'
            'CustomNameVisible:1b,CustomName:\'{"text":"Банкир","color":"gold"}\',Offers:{Recipes:[' + BANKER_RECIPES + ']},Rotation:[0f,0f]}')

for d, (city, color) in CITIES.items():
    # --- center_<d>: after place jigsaw, move probe marker to real plaza centre ---
    checks = [
        ('~17 ~ ~', '~17 ~ ~4', '~17 ~ ~-4', '~17 ~1 ~'),
        ('~-17 ~ ~', '~-17 ~ ~4', '~-17 ~ ~-4', '~-17 ~1 ~'),
        ('~ ~ ~17', '~4 ~ ~17', '~-4 ~ ~17', '~ ~1 ~17'),
        ('~ ~ ~-17', '~4 ~ ~-17', '~-4 ~ ~-17', '~ ~1 ~-17'),
    ]
    lines = []
    for i, (p, q1, q2, tp) in enumerate(checks):
        cond = 'if ' + ('block %s minecraft:grass_block ' % p) + ('if block %s minecraft:grass_block ' % q1) + ('if block %s minecraft:grass_block' % q2)
        if i == 0:
            lines.append('execute %s run tp @e[tag=cap_probe_%s,limit=1] %s' % (cond, d, tp))
        else:
            prev = ''.join('unless block %s minecraft:grass_block ' % checks[j][0] for j in range(i))
            lines.append('execute %s %s run tp @e[tag=cap_probe_%s,limit=1] %s' % (prev.rstrip(), cond, d, tp))
    open(os.path.join(FN, 'center_%s.mcfunction' % d), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')

    # --- city_<d>: positions relative to plaza centre (marker moved there, standing y+1) ---
    old = open(os.path.join(FN, 'city_%s.mcfunction' % d), encoding='utf-8').read().splitlines()
    smith = [l for l in old if 'darkrpg_cap_npc_smith' in l][0]
    inn = [l for l in old if 'darkrpg_cap_npc_inn' in l][0]
    for line, oldpos, newpos, oldrot, newrot in [
        (smith, '~14 ~1 ~17', '~-5 ~ ~', 'Rotation:[90f,0f]', 'Rotation:[-90f,0f]'),
        (inn, '~20 ~1 ~17', '~5 ~ ~', 'Rotation:[-90f,0f]', 'Rotation:[90f,0f]'),
    ]:
        assert oldpos in line and oldrot in line, d
        line = line.replace(oldpos, newpos).replace(oldrot, newrot)
    # rebuild smith/inn lines cleanly
    smith = smith.replace('~14 ~1 ~17', '~-5 ~ ~').replace('Rotation:[90f,0f]', 'Rotation:[-90f,0f]')
    inn = inn.replace('~20 ~1 ~17', '~5 ~ ~').replace('Rotation:[-90f,0f]', 'Rotation:[90f,0f]')
    new = [
        'waystones place ~ ~ ~ waystone %s' % city,
        'easy_npc preset import_new data darkrpg:easy_npc/preset/herald_%s.npc.snbt ~ ~ ~5' % d,
        smith,
        inn,
        banker_line(),
    ]
    open(os.path.join(FN, 'city_%s.mcfunction' % d), 'w', encoding='utf-8', newline='\n').write('\n'.join(new) + '\n')

    # --- finish_<d>: call center before city ---
    p = os.path.join(FN, 'finish_%s.mcfunction' % d)
    t = open(p, encoding='utf-8').read()
    oldcall = 'execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_%s,limit=1] run function darkrpg:capitals/city_%s\n' % (d, d)
    assert oldcall in t, d
    if 'capitals/center_%s' % d not in t:
        newcall = 'execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_%s,limit=1] run function darkrpg:capitals/center_%s\n' % (d, d) + oldcall
        t = t.replace(oldcall, newcall, 1)
        open(p, 'w', encoding='utf-8', newline='\n').write(t)
    print('updated', d)

print('--- center_north ---')
print(open(os.path.join(FN, 'center_north.mcfunction'), encoding='utf-8').read())
print('--- city_north (trim) ---')
for l in open(os.path.join(FN, 'city_north.mcfunction'), encoding='utf-8').read().splitlines():
    print(l[:170] + ('...' if len(l) > 170 else ''))
