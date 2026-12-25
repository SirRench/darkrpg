# -*- coding: utf-8 -*-
"""Generate camp traders (10 vanilla villagers, scoreboard flags in darkrpg.camp)."""
import os, io, re, sys, json
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

GAME = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
FN = os.path.join(GAME, 'config', 'paxi', 'datapacks', 'darkrpg-core', 'data', 'darkrpg', 'functions')
SV = os.path.join(FN, 'services')
os.makedirs(SV, exist_ok=True)

def rw(rel, text):
    p = os.path.join(FN, rel)
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('WROTE', rel, len(text))

def br(s, start):
    """Return index after matching closing bracket for s[start] in '{['."""
    open_ch = s[start]; close_ch = '}' if open_ch == '{' else ']'
    depth = 0
    for i in range(start, len(s)):
        if s[i] == open_ch: depth += 1
        elif s[i] == close_ch:
            depth -= 1
            if depth == 0: return i + 1
    raise ValueError('unmatched')

def extract_offers(line):
    i = line.index('Offers:{')
    j = br(line, i + len('Offers:'))
    return line[i:j]  # Offers:{Recipes:[...]}

def recipes_inner(offers):
    a = offers.index('Recipes:[') + len('Recipes:[')
    b = offers.rindex(']}')
    return offers[a:b]

# ---------- read legacy offers before deleting setup ----------
old_path = os.path.join(SV, 'setup.mcfunction')
old_lines = io.open(old_path, encoding='utf-8').read().splitlines()
legacy = {}
for l in old_lines:
    if not l.startswith('summon'): continue
    for key in ['smith', 'healer', 'scribe', 'stable']:
        if 'darkrpg_service_' + key in l:
            legacy[key] = l
assert set(legacy) == {'smith', 'healer', 'scribe', 'stable'}, legacy.keys()
legacy_offers = {k: extract_offers(v) for k, v in legacy.items()}

# ---------- trade helpers ----------
def trade(buy_id, buy_n, sell_id, sell_n, sell_tag=None, buy2=None):
    buy = '{id:"%s",Count:%db}' % (buy_id, buy_n)
    b2 = ''
    if buy2:
        b2 = ',buyB:{id:"%s",Count:%db}' % (buy2[0], buy2[1])
    sell = '{id:"%s",Count:%db%s}' % (sell_id, sell_n, (',tag:' + sell_tag) if sell_tag else '')
    return '{buy:%s%s,sell:%s,uses:0,maxUses:99999,xp:0,specialPrice:0,priceMultiplier:0.0f,demand:0,rewardExp:0b}' % (buy, b2, sell)

def copper(n): return 'coinsje:copper_coin', n
def iron(n): return 'coinsje:iron_coin', n
def gold(n): return 'coinsje:gold_coin', n

def sell_trade(buy, sell_id, sell_n=1, sell_tag=None):
    return trade(buy[0], buy[1], sell_id, sell_n, sell_tag)

def book_trade(buy, ench, lvl):
    tag = '{StoredEnchantments:[{id:"minecraft:%s",lvl:%ds}]}' % (ench, lvl)
    return trade(buy[0], buy[1], 'minecraft:enchanted_book', 1, tag)

def potion(ptype):
    return '{Potion:"minecraft:%s"}' % ptype

# ---------- trader definitions ----------
TRADERS = []  # (id, name, profession, x, z, offers)

# 1. Кузнец Гром (old offers unchanged)
TRADERS.append(('smith', 'Кузнец Гром', 'weaponsmith', 6, 0, recipes_inner(legacy_offers['smith'])))

# 2. Лекарь Мила (old 4 offers + 2 new potions)
healer_extra = ','.join([
    sell_trade(copper(18), 'minecraft:potion', 1, potion('night_vision')),
    sell_trade(copper(27), 'minecraft:potion', 1, potion('fire_resistance')),
])
TRADERS.append(('healer', 'Лекарь Мила', 'cleric', -6, 0, recipes_inner(legacy_offers['healer']) + ',' + healer_extra))

# 3. Конюх Добрыня (old offers unchanged)
TRADERS.append(('stable', 'Конюх Добрыня', 'farmer', 0, -6, recipes_inner(legacy_offers['stable'])))

# 4. Банкир
banker = [
    sell_trade(copper(9), 'coinsje:iron_coin', 1),
    sell_trade(iron(1), 'coinsje:copper_coin', 9),
    sell_trade(iron(9), 'coinsje:gold_coin', 1),
    sell_trade(gold(1), 'coinsje:iron_coin', 9),
]
TRADERS.append(('banker', 'Банкир', 'cartographer', -6, -6, ','.join(banker)))

# 5. Писарь Ян (new prices per plan)
scribe = []
for ench in ['protection', 'sharpness', 'unbreaking', 'efficiency', 'power', 'feather_falling']:
    scribe.append(book_trade(iron(2), ench, 2))
for ench, lvl in [('protection', 3), ('sharpness', 3), ('unbreaking', 3), ('efficiency', 3), ('power', 3), ('fire_aspect', 1), ('looting', 2)]:
    scribe.append(book_trade(iron(4), ench, lvl))
for ench, lvl in [('protection', 4), ('sharpness', 4), ('efficiency', 4), ('power', 4), ('fortune', 3), ('looting', 3), ('silk_touch', 1), ('fire_aspect', 2), ('thorns', 3)]:
    scribe.append(book_trade(gold(1), ench, lvl))
for ench in ['soul_speed', 'swift_sneak']:
    scribe.append(book_trade(gold(2), ench, 2))
scribe.append(book_trade(gold(3), 'mending', 1))
TRADERS.append(('scribe', 'Писарь Ян', 'librarian', 0, 6, ','.join(scribe)))

# 6. Зельевар
alch = []
alch += [
    sell_trade(copper(3), 'irons_spellbooks:common_ink', 1),
    sell_trade(copper(3), 'irons_spellbooks:fire_rune', 1),
    sell_trade(copper(3), 'irons_spellbooks:ice_rune', 1),
    sell_trade(copper(3), 'irons_spellbooks:lightning_rune', 1),
    sell_trade(copper(6), 'irons_spellbooks:blank_rune', 1),
    sell_trade(copper(6), 'irons_spellbooks:nature_rune', 1),
    sell_trade(copper(6), 'irons_spellbooks:protection_rune', 1),
    sell_trade(copper(6), 'irons_spellbooks:cooldown_rune', 1),
    sell_trade(copper(9), 'irons_spellbooks:uncommon_ink', 1),
    sell_trade(copper(18), 'irons_spellbooks:arcane_essence', 1),
    sell_trade(copper(18), 'irons_spellbooks:blood_vial', 1),
    sell_trade(copper(27), 'irons_spellbooks:rare_ink', 1),
    sell_trade(copper(27), 'irons_spellbooks:evocation_rune', 1),
    sell_trade(copper(27), 'irons_spellbooks:holy_rune', 1),
    sell_trade(copper(27), 'irons_spellbooks:blood_rune', 1),
    sell_trade(copper(27), 'irons_spellbooks:ender_rune', 1),
    sell_trade(gold(1), 'irons_spellbooks:arcane_rune', 1),
]
TRADERS.append(('alchemist', 'Зельевар', 'cleric', 6, 6, ','.join(alch)))

# 7. Повар
cook = []
cook += [
    sell_trade(copper(2), 'farmersdelight:cabbage_seeds', 1),
    sell_trade(copper(2), 'farmersdelight:tomato_seeds', 1),
    sell_trade(copper(2), 'farmersdelight:rice', 2),
    sell_trade(copper(3), 'farmersdelight:onion', 2),
    sell_trade(copper(3), 'farmersdelight:tomato', 2),
    sell_trade(copper(3), 'farmersdelight:cabbage', 2),
    sell_trade(copper(6), 'farmersdelight:beef_stew', 1),
    sell_trade(copper(6), 'farmersdelight:vegetable_soup', 1),
    sell_trade(copper(6), 'farmersdelight:apple_pie_slice', 2),
    sell_trade(copper(8), 'farmersdelight:cabbage_rolls', 2),
    sell_trade(copper(8), 'farmersdelight:stuffed_potato', 2),
    sell_trade(copper(9), 'nethersdelight:magma_gelatin', 1),
    sell_trade(copper(12), 'nethersdelight:nether_skewer', 1),
    sell_trade(copper(12), 'nethersdelight:hoglin_sirloin', 2),
    sell_trade(copper(15), 'nethersdelight:grilled_strider', 1),
    sell_trade(copper(18), 'farmersdelight:roast_chicken', 1),
    sell_trade(copper(18), 'farmersdelight:shepherds_pie', 1),
    sell_trade(copper(18), 'nethersdelight:strider_moss_stew', 1),
    sell_trade(copper(18), 'sereneseasons:calendar', 1),
    sell_trade(iron(1), 'nethersdelight:plate_of_stuffed_hoglin_ham', 1),
    sell_trade(iron(2), 'sereneseasons:season_sensor', 1),
]
TRADERS.append(('cook', 'Повар', 'butcher', -6, 6, ','.join(cook)))

# 8. Драконовод
drag = [
    sell_trade(copper(3), 'iceandfire:dragon_meal', 2),
    sell_trade(copper(10), 'iceandfire:dragon_meal', 8),
    sell_trade(copper(9), 'iceandfire:fire_stew', 1),
    sell_trade(copper(9), 'iceandfire:frost_stew', 1),
    sell_trade(copper(9), 'iceandfire:lightning_stew', 1),
    sell_trade(gold(1), 'iceandfire:ambrosia', 1),
]
TRADERS.append(('dragonkeeper', 'Драконовод', 'farmer', -8, 0, ','.join(drag)))

# 9. Наставник боя
trainer = [
    sell_trade(iron(2), 'epicfight:skillbook_guard', 1),
    sell_trade(iron(2), 'epicfight:skillbook_dodge', 1),
    sell_trade(iron(3), 'epicfight:skillbook_mover', 1),
    sell_trade(iron(4), 'epicfight:skillbook_passive', 1),
    sell_trade(gold(1), 'epicfight:skillbook_identity', 1),
]
TRADERS.append(('trainer', 'Наставник боя', 'armorer', 0, -8, ','.join(trainer)))

# ---------- write spawn functions + tick ----------
for tid, name, prof, x, z, offers in TRADERS:
    tags = '["darkrpg_camp_trader","darkrpg_trader_%s"]' % tid
    line = ('summon minecraft:villager ~%d ~ ~%d {VillagerData:{profession:"minecraft:%s",level:2,type:"minecraft:plains"},Xp:1,'
            'Tags:%s,NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,CustomNameVisible:1b,'
            'CustomName:\'{"text":"%s","color":"gold"}\',Offers:{Recipes:[%s]}}') % (x, z, prof, tags, name, offers)
    body = 'fill ~%d ~ ~%d ~%d ~1 ~%d minecraft:air\nsetblock ~%d ~-1 ~%d minecraft:coarse_dirt\n%s\n' % (x, z, x, z, x, z, line)
    rw('services/spawn_%s.mcfunction' % tid, body)

tick_lines = ['execute as @e[tag=darkrpg_service_npc] run kill @s']
for tid, name, prof, x, z, offers in TRADERS:
    tick_lines.append('execute if score #%s darkrpg.camp matches 1 unless entity @e[tag=darkrpg_trader_%s,distance=..96] run function darkrpg:services/spawn_%s' % (tid, tid, tid))
rw('services/tick.mcfunction', '\n'.join(tick_lines) + '\n')

# buyer: add camp trader tag
rw('buyer/spawn_villager.mcfunction', '''summon minecraft:villager ~6 ~ ~-6 {VillagerData:{profession:"minecraft:librarian",level:2,type:"minecraft:plains"},Xp:1,Tags:["darkrpg_camp_trader","darkrpg_buyer_npc"],NoAI:1b,Silent:1b,Invulnerable:1b,PersistenceRequired:1b,CustomNameVisible:1b,CustomName:'{"text":"Скупщик Варфоломей","color":"gold"}'}
''')

# ---------- update load.mcfunction ----------
lp = os.path.join(FN, 'load.mcfunction')
s = io.open(lp, encoding='utf-8').read()
if 'darkrpg.camp' not in s:
    flags = ['buyer', 'banker', 'stable', 'healer', 'smith', 'scribe', 'alchemist', 'cook', 'trainer', 'dragonkeeper']
    s += 'scoreboard objectives add darkrpg.camp dummy\n'
    for fl in flags:
        s += 'scoreboard players add #%s darkrpg.camp 0\n' % fl
    with io.open(lp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)
    print('WROTE load.mcfunction', len(s))

# ---------- update systems/second.mcfunction ----------
sp = os.path.join(FN, 'systems', 'second.mcfunction')
s2 = io.open(sp, encoding='utf-8').read()
old_block = '''execute as @e[tag=darkrpg_service_npc,tag=!darkrpg_service_v3] run kill @s
execute at @e[tag=darkrpg_camp,limit=1] unless entity @e[tag=darkrpg_service_npc,distance=..48] run function darkrpg:services/setup
execute as @a at @s run function darkrpg:buyer/tick
execute at @e[tag=darkrpg_camp,limit=1] unless entity @e[tag=darkrpg_buyer] run function darkrpg:buyer/setup
execute at @e[tag=darkrpg_camp,limit=1] unless entity @e[tag=darkrpg_buyer_npc] run function darkrpg:buyer/spawn_villager
'''
new_block = '''execute as @e[tag=darkrpg_service_npc] run kill @s
execute at @e[tag=darkrpg_camp,limit=1] run function darkrpg:services/tick
execute as @a at @s run function darkrpg:buyer/tick
execute at @e[tag=darkrpg_camp,limit=1] if score #buyer darkrpg.camp matches 1 unless entity @e[tag=darkrpg_buyer] run function darkrpg:buyer/setup
execute at @e[tag=darkrpg_camp,limit=1] if score #buyer darkrpg.camp matches 1 unless entity @e[tag=darkrpg_buyer_npc] run function darkrpg:buyer/spawn_villager
'''
assert old_block in s2, 'old block not found in second'
s2 = s2.replace(old_block, new_block)
with io.open(sp, 'w', encoding='utf-8', newline='\n') as f:
    f.write(s2)
print('WROTE systems/second.mcfunction', len(s2))

# ---------- delete legacy services/setup ----------
if os.path.exists(old_path):
    os.remove(old_path)
    print('REMOVED services/setup.mcfunction')

print('TRADERS:', [(t[0], t[1], t[2], t[3], t[4]) for t in TRADERS])
