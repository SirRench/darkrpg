# -*- coding: utf-8 -*-
"""Generate camp junk-buyer: valuation table, functions, Easy NPC preset, report."""
import os, sys, re, json, zipfile

ROOT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
DP = os.path.join(ROOT, 'config', 'paxi', 'datapacks', 'darkrpg-core')
DATA = os.path.join(DP, 'data')
FN = os.path.join(DATA, 'darkrpg', 'functions')
MODS = os.path.join(ROOT, 'mods')
DESK = os.path.join(os.environ['USERPROFILE'], 'Desktop')
JAVA_EXTRA = os.path.join(os.environ['APPDATA'], '.minecraft', 'libraries', 'net', 'minecraft', 'client', '1.20.1-20230612.114412', 'client-1.20.1-20230612.114412-extra.jar')

# ---------- collect all item ids ----------
items = {}
def add_item(i, ns=None):
    if ':' not in i: return
    ns2, path = i.split(':', 1)
    if '.' in path: return  # lang keys like animal_dictionary.desc / smithing_template.*.tooltip
    if not re.fullmatch(r'[a-z0-9_.\-]+:[a-z0-9_./\-]+', i): return
    items.setdefault(i, set()).add(ns2)
if os.path.exists(JAVA_EXTRA):
    z = zipfile.ZipFile(JAVA_EXTRA)
    for n in z.namelist():
        if n.startswith('assets/minecraft/models/item/') and n.endswith('.json'):
            add_item('minecraft:' + n.split('/')[-1][:-5])
        elif n == 'assets/minecraft/lang/en_us.json':
            try: d = json.loads(z.read(n))
            except Exception: d = {}
            for k in d:
                if k.startswith('item.minecraft.'): add_item(k[len('item.minecraft.'):].replace('.', ':') if False else 'minecraft:' + k[len('item.minecraft.'):])
for f in os.listdir(MODS):
    if not f.endswith('.jar'): continue
    try: z = zipfile.ZipFile(os.path.join(MODS, f))
    except Exception: continue
    for n in z.namelist():
        if n.endswith('lang/en_us.json') and n.startswith('assets/'):
            ns = n.split('/')[1]
            try: d = json.loads(z.read(n))
            except Exception: continue
            for k in d:
                if k.startswith('item.'):
                    p = k.split('.')
                    if len(p) >= 3: add_item(p[1] + ':' + '.'.join(p[2:]))
        elif n.startswith('assets/') and '/models/item/' in n and n.endswith('.json'):
            add_item(n.split('/')[1] + ':' + n.split('/')[-1][:-5])

# ---------- valuation: integer units, 64 units = 1 copper coin ----------
ZERO_PAT = re.compile(r'(spawn_egg|command_block|structure_block|structure_void|jigsaw|barrier|bedrock|debug_stick|knowledge_book|filled_map|bundle|light$|^air$|cave_air|void_air|moving_piston|piston_head|petrified_oak_slab|infested_|reinforced_deepslate|end_portal|end_gateway|budding_amethyst|dragon_fireball|ender_dragon_spawn_egg|guidebook|guide_book|ftbquests|easy_npc|coinsje|dummy|debug|test_item|creative_tab|banner_pattern|^dirt$|grass_block|coarse_dirt|rooted_dirt|podzol|mycelium|^mud$|^clay$|^clay_ball$|gravel|^sand$|red_sand|suspicious_sand|suspicious_gravel|^stone$|cobblestone|stone_bricks|smooth_stone|^deepslate$|cobbled_deepslate|tuff|calcite|dripstone_block|pointed_dripstone|netherrack|end_stone|basalt|blackstone|soul_sand|soul_soil|^snow$|snow_block|^ice$|packed_ice|blue_ice|powder_snow|frosted_ice|leaves|sapling|propagule|_seeds$|^seeds$|flower|tulip|dandelion|poppy|orchid|allium|bluet|daisy|cornflower|lily_of_the_valley|sunflower|lilac|rose_bush|peony|lily_pad|vine$|^vine$|moss_carpet|^grass$|tall_grass|^fern$|large_fern|dead_bush|seagrass|sea_pickle|kelp$|cobweb|hanging_roots|glow_lichen|sculk_vein|spore_blossom|big_dripleaf|small_dripleaf|azalea|roots$|crimson_roots|warped_roots|nether_sprouts|weeping_vines|twisting_vines|cave_vines|chorus_flower|^egg$|turtle_egg|frogspawn|^stick$|^torch$)', re.I)
# explicit unit prices (override/priority)
EXACT = {
 'minecraft:stick':1,'minecraft:torch':1,'minecraft:soul_torch':2,'minecraft:redstone_torch':2,
 'minecraft:bowl':2,'minecraft:paper':1,'minecraft:book':8,'minecraft:writable_book':16,'minecraft:written_book':16,
 'minecraft:enchanted_book':256,'minecraft:map':0,'minecraft:empty_map':64,'minecraft:compass':64,'minecraft:clock':64,
 'minecraft:recovery_compass':128,'minecraft:spyglass':64,'minecraft:shears':96,'minecraft:flint_and_steel':48,'minecraft:lead':32,
 'minecraft:name_tag':128,'minecraft:saddle':256,'minecraft:iron_horse_armor':256,'minecraft:golden_horse_armor':512,'minecraft:diamond_horse_armor':1024,
 'minecraft:coal':4,'minecraft:charcoal':4,'minecraft:flint':2,'minecraft:feather':1,'minecraft:string':1,'minecraft:bone':2,'minecraft:bone_meal':2,
 'minecraft:rotten_flesh':0,'minecraft:spider_eye':4,'minecraft:fermented_spider_eye':12,'minecraft:gunpowder':16,'minecraft:leather':8,'minecraft:rabbit_hide':4,
 'minecraft:ink_sac':2,'minecraft:glow_ink_sac':8,'minecraft:slime_ball':48,'minecraft:magma_cream':128,'minecraft:ghast_tear':512,'minecraft:blaze_rod':256,'minecraft:blaze_powder':96,
 'minecraft:ender_pearl':384,'minecraft:ender_eye':432,'minecraft:phantom_membrane':128,'minecraft:scute':64,'minecraft:armadillo_scute':64,'minecraft:heart_of_the_sea':864,'minecraft:nautilus_shell':192,
 'minecraft:prismarine_shard':16,'minecraft:prismarine_crystals':64,'minecraft:echo_shard':128,'minecraft:nether_star':12960,'minecraft:beacon':6480,'minecraft:dragon_egg':12960,
 'minecraft:elytra':6480,'minecraft:totem_of_undying':1944,'minecraft:heavy_core':2048,'minecraft:netherite_ingot':6480,'minecraft:netherite_scrap':1024,
 'minecraft:netherite_block':58320,'minecraft:diamond_block':15552,'minecraft:gold_block':15552,'minecraft:iron_block':2304,'minecraft:emerald_block':2304,
 'minecraft:lapis_block':576,'minecraft:redstone_block':288,'minecraft:copper_block':288,'minecraft:raw_iron_block':864,'minecraft:raw_gold_block':6912,'minecraft:raw_copper_block':144,
 'minecraft:amethyst_block':256,'minecraft:quartz_block':192,'minecraft:coal_block':36,'minecraft:ancient_debris':3888,'minecraft:crying_obsidian':96,'minecraft:obsidian':32,
 'minecraft:glowstone':16,'minecraft:shroomlight':16,'minecraft:magma_block':8,'minecraft:sea_lantern':128,'minecraft:prismarine':8,'minecraft:prismarine_bricks':8,'minecraft:dark_prismarine':8,
 'minecraft:iron_ingot':256,'minecraft:gold_ingot':1728,'minecraft:copper_ingot':32,'minecraft:diamond':1728,'minecraft:emerald':256,'minecraft:lapis_lazuli':64,
 'minecraft:redstone':32,'minecraft:quartz':48,'minecraft:amethyst_shard':32,'minecraft:iron_nugget':28,'minecraft:gold_nugget':192,'minecraft:raw_iron':96,'minecraft:raw_gold':768,'minecraft:raw_copper':16,
 'minecraft:glowstone_dust':16,'minecraft:netherite_upgrade_smithing_template':512,'minecraft:experience_bottle':32,'minecraft:honey_bottle':16,'minecraft:honeycomb':8,
 'minecraft:bread':8,'minecraft:apple':4,'minecraft:golden_apple':432,'minecraft:enchanted_golden_apple':2592,'minecraft:golden_carrot':64,'minecraft:carrot':2,'minecraft:potato':2,'minecraft:baked_potato':8,
 'minecraft:beetroot':2,'minecraft:wheat':2,'minecraft:cookie':2,'minecraft:cake':24,'minecraft:pumpkin_pie':8,'minecraft:sweet_berries':1,'minecraft:glow_berries':2,'minecraft:melon_slice':1,
 'minecraft:cooked_beef':16,'minecraft:cooked_porkchop':16,'minecraft:cooked_chicken':16,'minecraft:cooked_mutton':16,'minecraft:cooked_rabbit':16,'minecraft:cooked_cod':16,'minecraft:cooked_salmon':16,
 'minecraft:beef':8,'minecraft:porkchop':8,'minecraft:chicken':8,'minecraft:mutton':8,'minecraft:rabbit':8,'minecraft:cod':4,'minecraft:salmon':4,'minecraft:tropical_fish':8,'minecraft:pufferfish':8,
 'minecraft:sugar':2,'minecraft:sugar_cane':1,'minecraft:cactus':1,'minecraft:bamboo':1,'minecraft:kelp':0,'minecraft:dried_kelp':4,'minecraft:egg':2,'minecraft:turtle_egg':0,
 'minecraft:bucket':24,'minecraft:water_bucket':24,'minecraft:milk_bucket':24,'minecraft:lava_bucket':48,'minecraft:powder_snow_bucket':24,'minecraft:axolotl_bucket':64,'minecraft:tadpole_bucket':32,
 'minecraft:cod_bucket':48,'minecraft:salmon_bucket':48,'minecraft:tropical_fish_bucket':64,'minecraft:pufferfish_bucket':64,
 'minecraft:goat_horn':128,'minecraft:amethyst_shard':32,'minecraft:music_disc_13':512,'minecraft:music_disc_cat':512,
 'minecraft:chain':32,'minecraft:lantern':24,'minecraft:soul_lantern':32,'minecraft:campfire':8,'minecraft:soul_campfire':16,
 'minecraft:crafting_table':0,'minecraft:furnace':0,'minecraft:chest':2,'minecraft:barrel':2,'minecraft:bookshelf':16,'minecraft:ladder':0,
 'minecraft:spider_eye':4,'minecraft:fermented_spider_eye':12,'minecraft:firework_rocket':16,'minecraft:firework_star':8,
}
ALLOW_ZERO_EXACT = {'minecraft:map','minecraft:crafting_table','minecraft:furnace','minecraft:ladder'}
MATS = [('netherite',6480),('dragon',2048),('diamond',1728),('gold',1728),('gilded',1728),('nether_star',12960),('emerald',256),('iron',256),('steel',256),('silver',384),
        ('bronze',96),('brass',96),('copper',32),('amethyst',64),('lapis',64),('redstone',32),('quartz',48),('obsidian',48),('leather',32),('chain',128),('turtle',128),
        ('stone',4),('wood',8),('oak',8),('birch',8),('spruce',8),('jungle',8),('acacia',8),('dark_oak',8),('mangrove',8),('cherry',8),('crimson',8),('warped',8),('bamboo',8),('bone',16)]
def material_base(path, default=64):
    for k, v in MATS:
        if k in path: return v
    return default
TOOL_FACTOR = [('_sword',2),('_pickaxe',3),('_axe',3),('_shovel',1),('_hoe',2),('_spear',2),('_dagger',2),('_katana',3),('_scythe',3),('_mace',4),('_halberd',3),('_glaive',3),('_hammer',3),('_bow',2),('_crossbow',3),('_staff',3),('_wand',3)]
ARMOR_FACTOR = [('_helmet',3),('_chestplate',6),('_leggings',5),('_boots',2),('_hat',2),('_robe',4)]
JUNK_SUFFIX = re.compile(r'(_stairs|_slab|_wall|_fence|_fence_gate|_door|_trapdoor|_button|_pressure_plate|_sign|_hanging_sign|_boat|_chest_boat|_carpet|_banner|_bed|_glass|_pane|_bars|_ladder|_rail|_candle|_ore|_stem|_hyphae|_wood|_leaves|_sapling|_mushroom|_flower|_pot|_bush|_roots|_vines|_grass|_fern|_planks)$', re.I)
def price_item(i):
    ns, path = i.split(':', 1)
    if ns in ('coinsje', 'ftbquests', 'easy_npc'): return 0
    if i in EXACT: return EXACT[i]
    if i in ('minecraft:air',): return 0
    # exclude obvious junk/technical/building basics
    base_name = path.split('/')[-1]
    if ZERO_PAT.search(base_name): return 0
    if any(base_name.endswith(s) for s in ('_stairs','_slab','_wall','_fence','_fence_gate','_door','_trapdoor','_button','_pressure_plate','_sign','_hanging_sign','_boat','_chest_boat','_carpet','_banner','_bed','_glass','_pane','_bars','_ladder','_rail','_candle')):
        return 0
    if base_name.endswith(('_ore','_planks','_log','_stem','_hyphae','_wood')):
        if base_name.endswith('_log') or base_name.endswith('_stem') or base_name.endswith('_hyphae') or base_name.endswith('_wood'): return 2
        if base_name.endswith('_planks'): return 1
        return 0
    if base_name.endswith('_seeds') or base_name.endswith('sapling') or base_name.endswith('_leaves'): return 0
    # blocks: only valuable storage blocks
    if base_name.endswith('_block'):
        b = material_base(base_name, 0)
        if b >= 256: return b * 9
        return 0
    if base_name.endswith('_ingot') or base_name.endswith('_gem') or base_name.endswith('_shard') or base_name.endswith('_crystal') or base_name.endswith('_dust') or base_name.endswith('_nugget') or base_name.endswith('_scrap') or base_name.endswith('_rod'):
        b = material_base(base_name, 48)
        if base_name.endswith('_nugget'): b = b // 9
        if base_name.endswith('_dust') or base_name.endswith('_shard'): b = max(8, b // 4)
        return max(1, b)
    # tools / armor
    for suf, fac in TOOL_FACTOR:
        if base_name.endswith(suf):
            return max(2, material_base(base_name, 32) * fac)
    for suf, fac in ARMOR_FACTOR:
        if base_name.endswith(suf):
            return max(4, material_base(base_name, 32) * fac)
    # generic material names
    if base_name in ('iron_ingot','gold_ingot','copper_ingot','diamond','emerald','lapis_lazuli','redstone','quartz','coal','charcoal','leather','string','feather','flint','bone','gunpowder','paper','stick'):
        return 4
    if base_name.endswith('_dust') or base_name.endswith('_powder'): return 8
    if base_name.endswith('_fragment') or base_name.endswith('_relic') or base_name.endswith('_artifact') or base_name.endswith('_core') or base_name.endswith('_heart') or base_name.endswith('_totem'): return 256
    if base_name.endswith('_scale') or base_name.endswith('_hide') or base_name.endswith('_fang') or base_name.endswith('_claw') or base_name.endswith('_horn'): return 64
    if 'food' in base_name or base_name.startswith(('cooked_','raw_','roasted_','baked_','fried_','smoked_','grilled_')): return 8
    if base_name.endswith('_tier') or 'template' in base_name or 'upgrade' in base_name: return 256
    if base_name.endswith('_potion') or base_name == 'potion' or base_name.endswith('_spell_book') or base_name.endswith('_scroll') or 'spellbook' in base_name: return 256
    # basic terrain blocks are worthless, but tools/items with these prefixes (stone_axe, ice_dragon_heart, ...) keep their price
    if base_name.startswith(('dirt', 'grass', 'stone', 'cobble', 'deepslate', 'sand', 'snow', 'ice', 'netherrack', 'end_stone')) and not any(m in base_name for m in ('ore','block')): return 0
    # modded unknown item: small positive so buyer accepts almost anything (building blocks already excluded)
    return 16

prices = {}
for i in sorted(items):
    try:
        p = price_item(i)
    except Exception:
        p = 0
    # anti-arbitrage: smith sells netherite gear for 1 gold + 1 ingot (81 copper + ingot),
    # so buyer never pays more than 4608 units (72 copper) for non-block, non-ingot netherite items
    if 'netherite' in i.split(':', 1)[1] and p > 4608 and not i.endswith(('_block', '_ingot')):
        p = 4608
    prices[i] = max(0, int(p))
# explicit cheap overrides
prices['minecraft:stick'] = 1
prices['minecraft:dirt'] = 0; prices['minecraft:grass_block'] = 0; prices['minecraft:clay_ball'] = 0; prices['minecraft:rotten_flesh'] = 0
# remove weird zero-price entries from table (unbought)

# ---------- write functions ----------
os.makedirs(os.path.join(FN, 'buyer'), exist_ok=True)
def w(name, lines):
    p = os.path.join(FN, *name.split('/')) + '.mcfunction'
    open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')

table_lines = []
for i, p in prices.items():
    if p > 0:
        table_lines.append('execute if entity @s[nbt={SelectedItem:{id:"%s"}}] run scoreboard players set #units darkrpg.temp %d' % (i, p))
w('buyer/price_table', table_lines)

w('buyer/sell_hand', [
 'execute unless entity @s[tag=darkrpg_buyer_cd] run function darkrpg:buyer/sold_cd',
 'execute unless data entity @s SelectedItem run tellraw @s [{"text":"[Скупщик] ","color":"gold"},{"text":"Возьми предмет в основную руку (ПКМ не нужно — просто держи в руке).","color":"gray"}]',
 'execute if data entity @s SelectedItem run function darkrpg:buyer/evaluate'])
w('buyer/evaluate', [
 'scoreboard players set #units darkrpg.temp 0',
 'function darkrpg:buyer/price_table',
 'scoreboard players set #copper darkrpg.temp 0',
 'execute if score #units darkrpg.temp matches 0 run tellraw @s [{"text":"[Скупщик] ","color":"gold"},{"text":"Этот предмет я не покупаю.","color":"gray"}]',
 'execute if score #units darkrpg.temp matches 1.. run function darkrpg:buyer/pay'])
w('buyer/pay', [
 'execute store result score #cnt darkrpg.temp run data get entity @s SelectedItem.Count',
 'scoreboard players operation #total darkrpg.temp = #cnt darkrpg.temp',
 'scoreboard players operation #total darkrpg.temp *= #units darkrpg.temp',
 'scoreboard players operation #copper darkrpg.temp = #total darkrpg.temp',
 'scoreboard players operation #copper darkrpg.temp /= #sixtyfour darkrpg.state',
 'execute if score #copper darkrpg.temp matches 0 run tellraw @s [{"text":"[Скупщик] ","color":"gold"},{"text":"Слишком мало: возьми стак или вещь подороже.","color":"gray"}]',
 'execute if score #copper darkrpg.temp matches 1.. run function darkrpg:buyer/payout'])
w('buyer/payout', [
 'scoreboard players operation #pay_g darkrpg.temp = #copper darkrpg.temp',
 'scoreboard players operation #pay_g darkrpg.temp /= #eightyone darkrpg.state',
 'scoreboard players operation #rem darkrpg.temp = #copper darkrpg.temp',
 'scoreboard players operation #rem darkrpg.temp %= #eightyone darkrpg.state',
 'scoreboard players operation #pay_i darkrpg.temp = #rem darkrpg.temp',
 'scoreboard players operation #pay_i darkrpg.temp /= #nine darkrpg.state',
 'scoreboard players operation #pay_c darkrpg.temp = #rem darkrpg.temp',
 'scoreboard players operation #pay_c darkrpg.temp %= #nine darkrpg.state',
 'item replace entity @s weapon.mainhand with minecraft:air',
 'function darkrpg:buyer/pay_gold',
 'function darkrpg:buyer/pay_iron',
 'function darkrpg:buyer/pay_copper',
 'tellraw @s [{"text":"[Скупщик] ","color":"gold"},{"text":"Сделка! Выручка: "},{"score":{"name":"#copper","objective":"darkrpg.temp"},"color":"gold"},{"text":" медных монет (выдано монетами разного достоинства).","color":"gray"}]'])
for coin, key in [('gold','#pay_g'),('iron','#pay_i'),('copper','#pay_c')]:
    w('buyer/pay_'+coin, [
      'execute if score %s darkrpg.temp matches 1.. run give @s coinsje:%s_coin 1' % (key, coin),
      'execute if score %s darkrpg.temp matches 1.. run scoreboard players remove %s darkrpg.temp 1' % (key, key),
      'execute if score %s darkrpg.temp matches 1.. run function darkrpg:buyer/pay_%s' % (key, coin)])
w('buyer/setup', [
 'fill ~5 ~-1 ~-7 ~7 ~-1 ~-5 minecraft:coarse_dirt',
 'fill ~5 ~0 ~-7 ~7 ~3 ~-5 minecraft:air',
 'summon minecraft:armor_stand ~6 ~ ~-6 {Tags:["darkrpg_buyer"],Invisible:1b,NoGravity:1b,Marker:1b,Invulnerable:1b,CustomName:\'{"text":"Скупщик Варфоломей","color":"gold"}\'}',
 'easy_npc preset import_new data darkrpg:easy_npc/preset/buyer.npc.snbt ~6 ~ ~-6'])
w('buyer/tick', [
 'execute if predicate darkrpg:sneaking if entity @e[tag=darkrpg_buyer,distance=..4] unless entity @s[tag=darkrpg_buyer_cd] run function darkrpg:buyer/sell_hand'])
w('buyer/sold_cd', [
 'tag @s add darkrpg_buyer_cd',
 'schedule function darkrpg:buyer/clear_cd 40t'])
w('buyer/clear_cd', ['tag @a remove darkrpg_buyer_cd'])

# ---------- buyer Easy NPC preset ----------
pdir = os.path.join(DATA, 'darkrpg', 'easy_npc', 'preset')
dialog_text = r"<gold>Скупщик Варфоломей</gold>\n\n<gray>Покупаю всё, у чего есть цена. Возьми предмет в основную руку и зажми Shift рядом со мной — я назову цену и выдам монеты (медь, железо, золото).</gray>\n\n<gray>Дешёвые вещи — только стаком: например, 64 палки = 1 медная монета. Дёрн, землю, камень и мусор не покупаю. Инструменты и броня оцениваются по материалу и прочности.</gray>"
dialog = '{Label:"default",Name:"Скупщик Варфоломей",Priority:5,Texts:[{Text:%s}],Buttons:[{Label:"b_ok",Name:"Понятно",Actions:[{Type:"CLOSE_DIALOG"}]}]}' % json.dumps(dialog_text, ensure_ascii=False)
preset = """{
  PresetMetadata:{
    access:"PUBLIC",
    author:"DarkRPG",
    category:"Quest",
    created:1L,
    description:"Скупщик в лагере: покупает предмет из основной руки за монеты.",
    entityTypeId:"easy_npc:humanoid",
    modified:1L,
    name:"Скупщик Варфоломей",
    variantType:"JAYJASONBO",
    version:"1.0.0"
  },
  data:{
    ActionData:{ActionEventSet:{ON_INTERACTION:[{Type:"OPEN_DEFAULT_DIALOG"}]}},
    CustomName:'{"text":"Скупщик Варфоломей","color":"gold"}',
    CustomNameVisible:1b,
    DialogData:{DialogDataSet:[
      %s
    ],Type:"CUSTOM"},
    EasyNPCVersion:3,
    EntityAttribute:{IsInvulnerable:1b},
    Invulnerable:1b,
    PersistenceRequired:1b,
    ObjectiveData:{ObjectiveDataSet:[{Type:"LOOK_AT_PLAYER"},{Type:"LOOK_AT_RESET"}]},
    SkinData:{Name:"JAYJASONBO"},
    VariantType:"JAYJASONBO",
    id:"easy_npc:humanoid"
  }
}
""" % dialog
open(os.path.join(pdir, 'buyer.npc.snbt'), 'w', encoding='utf-8', newline='\n').write(preset)

# ---------- report ----------
buyable = {i:p for i,p in prices.items() if p>0}
zero = [i for i,p in prices.items() if p==0]
buckets = {'<1 меди (стак/пачка)': [], '1–9 меди': [], '10–80 меди': [], '81+ меди (золото+)': []}
for i,p in buyable.items():
    c = p/64.0
    if c < 1: buckets['<1 меди (стак/пачка)'].append((i,c))
    elif c < 10: buckets['1–9 меди'].append((i,c))
    elif c < 81: buckets['10–80 меди'].append((i,c))
    else: buckets['81+ меди (золото+)'].append((i,c))
lines = ['# DarkRPG — оценка предметов для скупщика', '', 'Единица расчёта: **1 медная монета = 64 юнита**. Цена предмета в юнитах; в руке продаётся весь стак, выручка = floor(кол-во × юнит / 64) медных монет, выплата жадная: 1 золотая = 81 медь, 1 железная = 9 меди.', '', '## Итог анализа', '- Всего распознано предметов: **%d**' % len(prices), '- Покупает (цена > 0): **%d**' % len(buyable), '- Не покупает (0): **%d** (дёрн, земля, камень, листва, саженцы, семена, цветы, технические блоки, яйца призыва, монеты, строительные блоки и т.п.)' % len(zero), '']
for k,v in buckets.items():
    lines.append('## %s — %d шт.' % (k, len(v)))
    ex = sorted(v, key=lambda x:-x[1])[:12]
    lines.append('Примеры: ' + ', '.join('`%s` (%.2f меди)' % (i,c) for i,c in ex))
    lines.append('')
lines += ['## Ключевые цены (за 1 предмет)', '| Предмет | Меди |', '|---|---|']
for i in ['minecraft:stick','minecraft:torch','minecraft:coal','minecraft:iron_ingot','minecraft:gold_ingot','minecraft:diamond','minecraft:emerald','minecraft:netherite_ingot','minecraft:nether_star','minecraft:netherite_helmet','minecraft:diamond_sword','minecraft:apple','minecraft:bread','minecraft:dirt','minecraft:grass_block','minecraft:cobblestone']:
    if i in prices: lines.append('| `%s` | %.2f |' % (i, prices[i]/64.0))
lines += ['', '## Не покупает (примеры)', ', '.join('`%s`' % x for x in sorted(zero)[:80]), '', '## Полная таблица', 'CSV: `C:\\Users\\komli\\Desktop\\DarkRPG_Цены_скупщика.csv` (предмет; юнитов; меди за 1 шт.; меди за стак).']
open(os.path.join(DESK, 'DarkRPG_Оценка_предметов.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
with open(os.path.join(DESK, 'DarkRPG_Цены_скупщика.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
    fh.write('item;units;copper_per_item;copper_per_stack64\n')
    for i,p in sorted(prices.items()):
        fh.write('%s;%d;%.4f;%.2f\n' % (i,p,p/64.0,p*64/64.0))
print('items', len(prices), 'buyable', len(buyable), 'zero', len(zero), 'price_table lines', len(table_lines))
print('buckets', {k: len(v) for k,v in buckets.items()})
