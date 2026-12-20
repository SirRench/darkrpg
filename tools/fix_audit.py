# -*- coding: utf-8 -*-
"""Fix audit issues: capitals arrival/finish/fallback, dead funcs, crime texts, trader herald protection."""
import os, sys

ROOT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
FN = os.path.join(ROOT, 'config', 'paxi', 'datapacks', 'darkrpg-core', 'data', 'darkrpg', 'functions')

def rd(rel):
    return open(os.path.join(FN, rel), encoding='utf-8').read()

def wr(rel, text):
    open(os.path.join(FN, rel), 'w', encoding='utf-8', newline='\n').write(text)

CITIES = {
    'north': dict(title='Северовенец', fl='-192 -1992 192 -1608'),
    'east':  dict(title='Вольноград', fl='1608 -192 1992 192'),
    'west':  dict(title='Древлелес', fl='-1992 -192 -1608 192'),
}

for d, info in CITIES.items():
    title, fl = info['title'], info['fl']
    # start: reset fallback flag
    p = 'capitals/start_%s.mcfunction' % d
    t = rd(p)
    line = 'scoreboard players set #built_%s darkrpg.state 2\n' % d
    assert line in t, p
    t = t.replace(line, line + 'scoreboard players set #cap_fb_%s darkrpg.state 0\n' % d, 1)
    wr(p, t)

    # fallback: mark fallback used
    p = 'capitals/fallback_%s.mcfunction' % d
    t = rd(p)
    assert 'cap_fb_' not in t, p
    wr(p, 'scoreboard players set #cap_fb_%s darkrpg.state 1\n' % d + t)

    # arrive: greet once per player and only after city built
    p = 'capitals/arrive_%s.mcfunction' % d
    wr(p, 'execute if score #built_%s darkrpg.state matches 1 unless entity @s[tag=darkrpg_cap_%s] run function darkrpg:capitals/spawn_%s\n' % (d, d, d))

    # spawn: add seen tag
    p = 'capitals/spawn_%s.mcfunction' % d
    t = rd(p)
    if not t.startswith('tag @s add darkrpg_cap_%s' % d):
        wr(p, 'tag @s add darkrpg_cap_%s\n' % d + t)

    # finish: robust success/failure, fallback only once
    fail_lines = [
        'execute if score #cap_ok darkrpg.state matches 1 at @e[tag=cap_probe_%s,limit=1] run function darkrpg:capitals/city_%s' % (d, d),
        'execute if score #cap_ok darkrpg.state matches 1 run scoreboard players set #built_%s darkrpg.state 1' % d,
        'execute if score #cap_ok darkrpg.state matches 1 run forceload remove %s' % fl,
        'execute if score #cap_ok darkrpg.state matches 1 run kill @e[tag=cap_probe_%s]' % d,
        'execute if score #cap_ok darkrpg.state matches 1 run tellraw @a [{"text":"[Мир] ","color":"gold"},{"text":"Столица %s возведена.","color":"gray"}]' % title,
        'execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_%s darkrpg.state matches 1 run scoreboard players set #built_%s darkrpg.state 3' % (d, d),
        'execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_%s darkrpg.state matches 1 run forceload remove %s' % (d, fl),
        'execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_%s darkrpg.state matches 1 run kill @e[tag=cap_probe_%s]' % (d, d),
        'execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_%s darkrpg.state matches 1 run tellraw @a [{"text":"[Мир] ","color":"red"},{"text":"Не удалось возвести столицу %s — проверьте latest.log.","color":"gray"}]' % (d, title),
        'execute if score #cap_ok darkrpg.state matches 0 if score #cap_fb_%s darkrpg.state matches 0 run function darkrpg:capitals/fallback_%s' % (d, d),
    ]
    wr('capitals/finish_%s.mcfunction' % d, '\n'.join([
        'scoreboard players set #cap_ok darkrpg.state 0',
        'execute at @e[tag=cap_probe_%s,limit=1] store success score #cap_ok darkrpg.state run place jigsaw fortified_towns:fortress_citystart fortified_towns:fortress_city_lower 7 ~ ~ ~' % d,
    ] + fail_lines) + '\n')

# delete dead build_/place_ capitals chain
for d in CITIES:
    for n in ('build_%s' % d, 'place_%s' % d):
        p = os.path.join(FN, 'capitals', n + '.mcfunction')
        if os.path.exists(p):
            os.remove(p)
            print('removed', n)

# crime texts to match actual geometry (holding cell -> cell with guard/chests/ladder)
p = 'crime/put_in_jail.mcfunction'
t = rd(p)
old = 'Вы арестованы! Вещи изъяты и лежат в сундуках у стражника. Через 30 секунд вы выйдете в комнату охраны — заберите снаряжение и поднимитесь по лестнице.'
new = 'Вы арестованы! Вещи изъяты и лежат в сундуках. Через 30 секунд вы выйдете к стражнику — заберите снаряжение и поднимитесь по лестнице.'
assert old in t, p
wr(p, t.replace(old, new, 1))

p = 'crime/release.mcfunction'
t = rd(p)
old = 'Вы освобождены. Заберите вещи из сундуков у стражника.'
new = 'Вы освобождены. Заберите вещи из сундуков и поднимитесь по лестнице.'
assert old in t, p
wr(p, t.replace(old, new, 1))

# elder_tick / spawn_herald: never convert capital traders into heralds
p = 'npc/elder_tick.mcfunction'
t = rd(p)
old = 'distance=..28,tag=!darkrpg_service_npc]'
assert t.count(old) == 1, (p, t.count(old))
wr(p, t.replace(old, 'distance=..28,tag=!darkrpg_service_npc,tag=!darkrpg_cap_trader]'))

p = 'npc/spawn_herald.mcfunction'
t = rd(p)
old = 'limit=1,tag=!darkrpg_service_npc]'
assert t.count(old) == 4, (p, t.count(old))
wr(p, t.replace(old, 'limit=1,tag=!darkrpg_service_npc,tag=!darkrpg_cap_trader]'))

# load: init fallback flags + recover interrupted capital builds
p = 'load.mcfunction'
t = rd(p)
anchor = 'execute unless score #ws_west darkrpg.state matches -2147483648..2147483647 run scoreboard players set #ws_west darkrpg.state 0\n'
assert anchor in t, p
add = [
    'execute unless score #cap_fb_north darkrpg.state matches -2147483648..2147483647 run scoreboard players set #cap_fb_north darkrpg.state 0',
    'execute unless score #cap_fb_east darkrpg.state matches -2147483648..2147483647 run scoreboard players set #cap_fb_east darkrpg.state 0',
    'execute unless score #cap_fb_west darkrpg.state matches -2147483648..2147483647 run scoreboard players set #cap_fb_west darkrpg.state 0',
    'execute if score #built_north darkrpg.state matches 2 run forceload remove -192 -1992 192 -1608',
    'execute if score #built_east darkrpg.state matches 2 run forceload remove 1608 -192 1992 192',
    'execute if score #built_west darkrpg.state matches 2 run forceload remove -1992 -192 -1608 192',
    'execute if score #built_north darkrpg.state matches 2 run kill @e[tag=cap_probe_north]',
    'execute if score #built_east darkrpg.state matches 2 run kill @e[tag=cap_probe_east]',
    'execute if score #built_west darkrpg.state matches 2 run kill @e[tag=cap_probe_west]',
    'execute if score #built_north darkrpg.state matches 2 run scoreboard players set #built_north darkrpg.state 0',
    'execute if score #built_east darkrpg.state matches 2 run scoreboard players set #built_east darkrpg.state 0',
    'execute if score #built_west darkrpg.state matches 2 run scoreboard players set #built_west darkrpg.state 0',
]
if '#cap_fb_north' not in t:
    wr(p, t.replace(anchor, anchor + '\n'.join(add) + '\n', 1))
print('done')
