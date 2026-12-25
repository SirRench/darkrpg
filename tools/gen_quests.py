# -*- coding: utf-8 -*-
# ВНИМАНИЕ: этот файл устарел относительно текущих глав в config/ftbquests (другие id/структура). Не запускать без сверки: перезапишет актуальные главы.
"""DarkRPG FTB Quests generator. Part 1: tutorial (10), adventurer handbook (15), camp upgrade (10).
Story / Ice and Fire / Backpack chapters are added in the next step."""
import os, json, hashlib, re, sys, io
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
QDIR = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg', 'config', 'ftbquests', 'quests', 'chapters')
os.makedirs(QDIR, exist_ok=True)

def hid(key):
    return hashlib.md5(('darkrpg:' + key).encode('utf-8')).hexdigest().upper()[:16]

def j(s):
    return json.dumps(s, ensure_ascii=False)

def icon_of(q):
    ic = q.get('icon')
    if isinstance(ic, dict):
        return snbt(ic)
    return j(ic)

def snbt(v):
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (int, float)): return str(v)
    if isinstance(v, str):
        if v.startswith('@LONG@'): return v[6:] + 'L'
        return j(v)
    if isinstance(v, list): return '[' + ', '.join(snbt(x) for x in v) + ']'
    if isinstance(v, dict):
        return '{' + ', '.join(f'{k}: {snbt(val)}' for k, val in v.items()) + '}'
    raise TypeError(type(v))

def item_task(qkey, item, count=1, consume=False, idx=0):
    t = {'count': f'@LONG@{count}' if count > 1 else '@LONG@1', 'id': hid(f'{qkey}:task{idx}'), 'item': item, 'type': 'item'}
    if consume: t['consume_items'] = True
    return t

def stat_task(qkey, stat, value=1, idx=0):
    return {'id': hid(f'{qkey}:task{idx}'), 'stat': stat, 'type': 'stat', 'value': value}

def kill_task(qkey, entity, value, idx=0):
    return {'entity': entity, 'id': hid(f'{qkey}:task{idx}'), 'type': 'kill', 'value': f'@LONG@{value}'}

def adv_task(qkey, advancement, idx=0):
    return {'advancement': advancement, 'criterion': '', 'id': hid(f'{qkey}:task{idx}'), 'type': 'advancement'}

def check_task(qkey, idx=0):
    return {'id': hid(f'{qkey}:task{idx}'), 'type': 'checkmark'}

def loc_task(qkey, x, y, z, sx, sy, sz, idx=0):
    return {'dimension': 'minecraft:overworld', 'id': hid(f'{qkey}:task{idx}'), 'ignore_dimension': False,
            'position': ('IARRAY', x, y, z), 'size': ('IARRAY', sx, sy, sz), 'type': 'location'}

def reward_xp(qkey, xp):
    return {'id': hid(f'{qkey}:xp'), 'type': 'xp', 'xp': xp}

def reward_item(qkey, item, count, tag=None):
    return {'count': count, 'id': hid(f'{qkey}:item:{item}:{tag or ""}'), 'item': item, 'type': 'item'}

def reward_cmd(qkey, cmd, idx=0):
    return {'auto': 'invisible', 'command': cmd, 'elevate_perms': True, 'exclude_from_claim_all': True,
            'id': hid(f'{qkey}:cmd{idx}'), 'silent': True, 'type': 'command'}

def render_task(t):
    parts = []
    for k, v in t.items():
        if isinstance(v, tuple) and v and v[0] == 'IARRAY':
            parts.append(f'{k}: [I;\n\t\t\t\t\t{v[1]}\n\t\t\t\t\t{v[2]}\n\t\t\t\t\t{v[3]}\n\t\t\t\t]')
        else:
            parts.append(f'{k}: {snbt(v)}')
    return '{\n\t\t\t\t' + '\n\t\t\t\t'.join(parts) + '\n\t\t\t}'

def render_quest(q):
    lines = []
    if q.get('deps'):
        lines.append('\t\t\tdependencies: ' + json.dumps(q['deps']))
    if q.get('can_repeat'):
        lines.append('\t\t\tcan_repeat: true')
    lines.append('\t\t\tdescription: [')
    for d in q['desc']:
        lines.append('\t\t\t\t' + j(d))
    lines.append('\t\t\t]')
    lines.append('\t\t\ticon: ' + icon_of(q))
    lines.append('\t\t\tid: ' + j(q['id']))
    if q.get('rewards'):
        lines.append('\t\t\trewards: [')
        rl = []
        for r in q['rewards']:
            rl.append('\t\t\t\t{\n' + '\n'.join('\t\t\t\t\t' + f'{k}: {snbt(v)}' for k, v in r.items()) + '\n\t\t\t\t}')
        lines.append(',\n'.join(rl))
        lines.append('\t\t\t]')
    lines.append('\t\t\ttasks: [')
    lines.append(',\n'.join(render_task(t) for t in q['tasks']))
    lines.append('\t\t\t]')
    lines.append('\t\t\ttitle: ' + j(q['title']))
    lines.append(f"\t\t\tx: {q.get('x', 0.0)}d")
    lines.append(f"\t\t\ty: {q.get('y', 0.0)}d")
    return '\t\t{\n' + '\n'.join(lines) + '\n\t\t}'

def write_chapter(fn, title, icon, order, quests):
    chapter = {
        'default_hide_dependency_lines': False,
        'default_quest_shape': 'circle',
        'filename': fn[:-5],
        'group': '',
        'icon': icon,
        'id': hid('chapter:' + fn),
        'order_index': order,
        'quest_links': [],
        'quests': quests,
        'title': title,
    }
    out = ['{']
    out.append('\tdefault_hide_dependency_lines: false')
    out.append('\tdefault_quest_shape: "circle"')
    out.append(f'\tfilename: {j(fn[:-5])}')
    out.append('\tgroup: ""')
    out.append(f'\ticon: {j(icon)}')
    out.append(f'\tid: {j(chapter["id"])}')
    out.append(f'\torder_index: {order}')
    out.append('\tquest_links: [ ]')
    out.append('\tquests: [')
    out.append(',\n'.join(render_quest(q) for q in quests))
    out.append('\t]')
    out.append(f'\ttitle: {j(title)}')
    out.append('}')
    with open(os.path.join(QDIR, fn), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')

# generic quest builder
def mk(key, title, desc, icon, tasks, xp, deps=None, x=0.0, y=0.0, items=None, extra=None, copper=0, repeat=False):
    rewards = [reward_xp(key, xp)]
    if copper:
        rewards.append(reward_item(key, 'coinsje:copper_coin', copper))
    for (it, cnt) in (items or []):
        rewards.append(reward_item(key, it, cnt))
    if extra:
        rewards.extend(extra)
    q = {'id': hid(key), 'title': title, 'desc': desc, 'icon': icon, 'tasks': tasks, 'rewards': rewards, 'x': float(x), 'y': float(y)}
    if deps:
        q['deps'] = [hid(d) for d in (deps if isinstance(deps, (list, tuple)) else [deps])]
    if repeat:
        q['can_repeat'] = True
    return q

# ======================= 1. Tutorial (10) =======================
T = []
def T_add(key, title, desc, icon, tasks, xp, deps, items=None, copper=0):
    T.append(mk(key, title, desc, icon, tasks, xp, deps, x=len(T) * 2, y=0, items=items, copper=copper))
T_add('tut_book', 'Спутник авантюриста', [
   'Ты — последний из гильдии авантюристов. Зима уже пришла, но у костра есть припасы.',
   'Возьми «Спутник авантюриста» (он уже в инвентаре) — это твоя карта выживания.',
   'Справа на экране: сезон, день и сколько дней до его смены. После обучения откроется необязательная глава «Учебник авантюриста», а после «Торговли и монетами» — «Улучшение лагеря».'],
   'minecraft:written_book', [item_task('tut_book', 'minecraft:written_book', 1)], 20, None, [('minecraft:bread', 2)])
T_add('tut_bench', 'Древесина и верстак', [
   'Для начала нужны доски и верстак.',
   'Добудь 4 дубовых бревна (они лежат в сундуке у костра) и скрафти верстак.'],
   'minecraft:crafting_table', [item_task('tut_bench', 'minecraft:oak_log', 4, idx=0), item_task('tut_bench', 'minecraft:crafting_table', 1, idx=1)], 25, ['tut_book'], [('minecraft:torch', 4)])
T_add('tut_tools', 'Инструменты', [
   'Без инструментов не построить дом и не пережить зиму.',
   'Скрафти деревянную кирку (доски и палки). Использованная кирка тоже подойдёт.'],
   'minecraft:wooden_pickaxe', [item_task('tut_tools', 'minecraft:wooden_pickaxe', 1)], 30, ['tut_bench'], [('minecraft:bread', 2)])
T_add('tut_stone', 'Каменный век', [
   'Каменная кирка добывает руду, а печь нужна для готовки и переплавки.',
   'Скрафти каменную кирку и печь (8 булыжников кольцом).'],
   'minecraft:stone_pickaxe', [item_task('tut_stone', 'minecraft:stone_pickaxe', 1, idx=0), item_task('tut_stone', 'minecraft:furnace', 1, idx=1)], 35, ['tut_tools'], [('minecraft:bread', 3)])
T_add('tut_food', 'Первая еда', [
   'Голодным долго не протянешь. Съешь любую еду (ПКМ, держа её в руке).',
   'Хлеб, яблоко или мясо — подойдёт всё.'],
   'minecraft:bread', [adv_task('tut_food', 'darkrpg:tutorial/first_food')], 25, ['tut_stone'], [('minecraft:apple', 2)])
T_add('tut_coal', 'Уголь для зимы', [
   'Собери 6 угля каменной киркой (или поищи в сундуках и деревне).',
   'Уголь пригодится для факелов и печи.'],
   'minecraft:coal', [item_task('tut_coal', 'minecraft:coal', 6)], 30, ['tut_stone'], [('minecraft:torch', 6)])
T_add('tut_night', 'Ночной дозор', [
   'Возьми оружие (каменный или железный меч). Бой в Epic Fight: блок, парирование и уклонение важнее простого спама удара.',
   'Убей 5 любых враждебных мобов (зомби, скелеты, пауки, криперы и т.п.). Мирные животные не считаются.',
   'В первые пять игровых дней враждебные события возле тебя не появятся — обычные ночные мобы остаются.'],
   'minecraft:iron_sword', [adv_task('tut_night', 'darkrpg:tutorial/night_watch')], 40, ['tut_food', 'tut_coal'], None, copper=4)
T_add('tut_sleep', 'Тёплый ночлег', [
   'Поспи в кровати или в спальнике рюкзака Traveler\'s Backpack.',
   'Спальник не меняет точку возрождения. Если спальник не засчитан — поставь обычную кровать.'],
   'minecraft:red_bed', [stat_task('tut_sleep', 'minecraft:sleep_in_bed', 1)], 30, ['tut_night'], [('minecraft:bread', 2)])
T_add('tut_trade', 'Торговля и монеты', [
   'Монеты пригодятся для обмена у Банкира в лагере: 9 медных = 1 железная, 9 железных = 1 золотая.',
   'Добудь 9 медных монет — награды за квесты, доски Bountiful или торговля.',
   'Банкир появится после квеста «Казна» в главе «Улучшение лагеря». Доски Bountiful выдают заказы, а не торгуют.'],
   'minecraft:emerald', [item_task('tut_trade', 'coinsje:copper_coin', 9)], 35, ['tut_sleep'], None, copper=4)
T_add('tut_iron', 'Железо и дорога', [
   'Переплавь руду в печи и собери 4 железных слитка.',
   'Обелиски в деревнях и у лагеря — бесплатный быстрый переход между открытыми точками; активируй их по пути.'],
   'minecraft:iron_ingot', [item_task('tut_iron', 'minecraft:iron_ingot', 4)], 40, ['tut_trade'], [('minecraft:bucket', 1)])
write_chapter('tutorial.snbt', 'Обучение', 'minecraft:campfire', 0, T)

# ======================= 2. Adventurer's Handbook (15) =======================
A = []
def A_add(key, title, desc, icon, tasks, xp, deps, items=None, copper=0, x=0.0, y=0.0):
    A.append(mk(key, title, desc, icon, tasks, xp, deps, x=x, y=y, items=items, copper=copper))

ROOT = ['tut_iron']
A_add('adv_corpse', 'Могила и рюкзак', [
  'Corpse оставляет после смерти труп со всем инвентарём, бронёй, оффхендом и Curios (включая рюкзак).',
  'Труп не исчезает со временем; открыть его можешь только ты. Подойди и забери вещи.',
  'Рюкзак Traveler\'s Backpack надевается на спину, внутри есть спальник для ночлега в дороге (точку возрождения он не меняет).',
  'Отметь выполнение галочкой в задании.'], 'minecraft:chest',
  [check_task('adv_corpse')], 20, ROOT, [('minecraft:torch', 8)], x=0, y=0)

A_add('adv_waystone_use', 'Обелиск', [
  'Waystones добавляет обелиски — точки быстрого перемещения. Они стоят в деревнях и в лагере.',
  'Подойди к обелиску и активируй его (ПКМ). После этого между открытыми обелисками можно телепортироваться.',
  'Отметь галочкой, когда активируешь первый обелиск.'], 'waystones:waystone',
  [check_task('adv_waystone_use')], 25, ROOT, [('waystones:warp_dust', 4)], x=0, y=2)
A_add('adv_waystone_warp', 'Варп-камень', [
  'Варп-камень — переносной обелиск: подержи его в руке, чтобы открыть список открытых точек и телепортироваться.',
  'Скрафти варп-камень (рецепт смотри в JEI) или найди его в сундуках.',
  'Держи варп-камень в инвентаре — задача проверит его наличие.'], 'waystones:warp_stone',
  [item_task('adv_waystone_warp', 'waystones:warp_stone', 1)], 30, ['adv_waystone_use'], [('waystones:warp_scroll', 1)], x=2, y=2)

A_add('adv_bountiful_take', 'Заказ на доске', [
  'Доски заказов Bountiful стоят в деревнях. Подойди к доске и возьми заказ (ПКМ).',
  'У заказа есть цель (принести предметы, убить мобов и т.п.), награда и срок; сдать его можно на той же доске.',
  'Отметь галочкой, когда возьмёшь первый заказ.'], 'bountiful:decree',
  [check_task('adv_bountiful_take')], 25, ROOT, [('minecraft:bread', 4)], x=0, y=4)
A_add('adv_bountiful_complete', 'Сдать заказ', [
  'Выполни взятый заказ и сдай его на доске Bountiful — ждать таймер не нужно.',
  'За заказы платят медью, железными монетами и полезными предметами; декрет (decree) меняет пул заказов.',
  'Отметь галочкой, когда сдашь первый заказ.'], 'bountiful:decree',
  [check_task('adv_bountiful_complete')], 35, ['adv_bountiful_take'], None, copper=4, x=2, y=4)

A_add('adv_seasons_calendar', 'Календарь сезонов', [
  'Подсезон длится 5 дней, сезон — 15, год — 60. Сезоны меняют погоду, урожай и вид мира.',
  'Календарь Serene Seasons показывает текущий сезон и его день; датчик сезонов (season_sensor) можно поставить дома.',
  'Скрафти или купи календарь (у Повара — 18 меди) и держи его в инвентаре.'], 'sereneseasons:calendar',
  [item_task('adv_seasons_calendar', 'sereneseasons:calendar', 1)], 25, ROOT, [('minecraft:paper', 4)], x=0, y=6)
A_add('adv_seasons_winter', 'Зимние культуры', [
  'Зимой большинство культур не растёт. Исключения — капуста Farmer\'s Delight, снежники и ели; теплица из стекла помогает и в холод.',
  'Посади капусту (семена капусты продаёт Повар) и собери 3 кочана. Держи их в инвентаре.',
  'Семена и овощи не списываются, если не просит задача.'], 'farmersdelight:cabbage',
  [item_task('adv_seasons_winter', 'farmersdelight:cabbage', 3)], 30, ['adv_seasons_calendar'], [('farmersdelight:cabbage_seeds', 2)], x=2, y=6)

A_add('adv_epicfight_bokken', 'Боккен и стойка', [
  'Epic Fight меняет бой: выносливость, комбо, блок, парирование и уклонение. Клавиша N открывает дерево навыков Epic Fight, K — дерево Pufferfish.',
  'Скрафти боккен (epicfight:bokken) и поставь стойку для брони — на ней удобно тренироваться.',
  'Держи боккен и стойку для брони в инвентаре.'], 'epicfight:bokken',
  [item_task('adv_epicfight_bokken', 'epicfight:bokken', 1, idx=0), item_task('adv_epicfight_bokken', 'minecraft:armor_stand', 1, idx=1)], 30, ROOT, [('minecraft:bread', 3)], x=4, y=0)
A_add('adv_epicfight_combat', 'Блок и уклонение', [
  'Блок держи правой кнопкой, уклонение — Alt. Парирование в нужный момент оглушает врага.',
  'Не спамь удары: следи за выносливостью. Потренируйся в бою с любым мобом.',
  'Отметь выполнение галочкой.'], 'minecraft:shield',
  [check_task('adv_epicfight_combat')], 35, ['adv_epicfight_bokken'], [('minecraft:cooked_beef', 2)], x=6, y=0)
A_add('adv_epicfight_skillbook', 'Книги навыков', [
  'Книги навыков Epic Fight открывают активные приёмы: стойку, уклонение, движение, пассивные узлы.',
  'Книги продаёт Наставник боя в лагере (появляется после «Тренировочной площадки» в «Улучшении лагеря»).',
  'Купи или получи любую книгу навыков и держи её в инвентаре.'], 'epicfight:skillbook_guard',
  [item_task('adv_epicfight_skillbook', 'epicfight:skillbook_guard', 1)], 45, ['adv_epicfight_combat'], [('minecraft:iron_ingot', 1)], x=8, y=0)

A_add('adv_spell_book', 'Книга заклинаний', [
  'Iron\'s Spellbooks — большая магическая система: огонь, лёд, молнии, кровь, святость, эндер и другие школы.',
  'Скрафти первую книгу заклинаний — «Хлипкий журнал» (Flimsy Journal, irons_spellbooks:copper_spell_book); рецепт смотри в JEI.',
  'Держи книгу в инвентаре.'], 'irons_spellbooks:copper_spell_book',
  [item_task('adv_spell_book', 'irons_spellbooks:copper_spell_book', 1)], 30, ROOT, [('irons_spellbooks:common_ink', 2)], x=4, y=2)
A_add('adv_spell_inscription', 'Стол начертаний', [
  'На столе начертаний (inscription_table) можно изучить свитки заклинаний и создать новые.',
  'Скрафти стол начертаний по рецепту из JEI и держи его в инвентаре.'], 'irons_spellbooks:inscription_table',
  [item_task('adv_spell_inscription', 'irons_spellbooks:inscription_table', 1)], 35, ['adv_spell_book'], [('irons_spellbooks:common_ink', 3)], x=6, y=2)
A_add('adv_spell_scroll_forge', 'Кузница свитков', [
  'Кузница свитков (scroll_forge) создаёт свитки заклинаний из чернил, рун и материалов.',
  'Построй кузницу свитков и держи её в инвентаре.'], 'irons_spellbooks:scroll_forge',
  [item_task('adv_spell_scroll_forge', 'irons_spellbooks:scroll_forge', 1)], 35, ['adv_spell_inscription'], [('irons_spellbooks:uncommon_ink', 1)], x=8, y=2)
A_add('adv_spell_arcane_anvil', 'Кузнец чар', [
  'Кузнец чар (arcane_anvil) улучшает книгу заклинаний, меняет заклинания и усиливает снаряжение магов.',
  'Скрафти кузнец чар и держи его в инвентаре.'], 'irons_spellbooks:arcane_anvil',
  [item_task('adv_spell_arcane_anvil', 'irons_spellbooks:arcane_anvil', 1)], 45, ['adv_spell_scroll_forge'], [('irons_spellbooks:arcane_essence', 1)], x=10, y=2)

A_add('adv_traders_camp', 'Банкир и Скупщик', [
  'Банкир меняет монеты: 9 медных ↔ 1 железная, 9 железных ↔ 1 золотая. Он появляется после «Казны» в «Улучшении лагеря».',
  'Скупщик Варфоломей покупает предметы: возьми предмет в основную руку и зажми Shift рядом с ним. Он появляется после «Скупочного уголка».',
  'Отметь галочкой, когда познакомишься с обоими.'], 'coinsje:iron_coin',
  [check_task('adv_traders_camp')], 30, ROOT, None, copper=3, x=4, y=4)

write_chapter('adventurer.snbt', 'Учебник авантюриста', 'minecraft:book', 1, A)

# ======================= 3. Camp upgrade (10, independent) =======================
CAMP = []
camp = [
 ('camp_buyer', 'Скупочный уголок', [
   'Собери и держи в инвентаре (предметы не списываются): сундук 1, факел 4, дубовые доски 8.',
   'После сдачи в лагере появится Скупщик Варфоломей. Он покупает предметы из основной руки: зажми Shift рядом с ним.',
   'Он не берёт дёрн и мусор; дешёвые вещи — только стаком (64 палки = 1 медь).'],
   'minecraft:chest', [('minecraft:chest', 1), ('minecraft:torch', 4), ('minecraft:oak_planks', 8)], 60, '#buyer', [('minecraft:chest', 1)]),
 ('camp_banker', 'Казна', [
   'Собери и держи в инвентаре (предметы не списываются): сундук 1, медных монет 9.',
   'После сдачи в лагере появится Банкир. Он меняет монеты: 9 медных ↔ 1 железная, 9 железных ↔ 1 золотая.'],
   'coinsje:iron_coin', [('minecraft:chest', 1), ('coinsje:copper_coin', 9)], 70, '#banker', [('minecraft:iron_ingot', 2)]),
 ('camp_stable', 'Конюшня', [
   'Собери и держи в инвентаре (предметы не списываются): блок сена 4, яблоки 4, поводок 2.',
   'После сдачи в лагере появится Конюх Добрыня. Он продаёт лошадь, седло и железную конскую броню за 3 железные монеты, яблоки 4 шт. — за 1 медную.'],
   'minecraft:saddle', [('minecraft:hay_block', 4), ('minecraft:apple', 4), ('minecraft:lead', 2)], 70, '#stable', [('minecraft:apple', 8)]),
 ('camp_healer', 'Лазарет', [
   'Собери и держи в инвентаре (предметы не списываются): белая кровать 2, ведро молока 2, стеклянная бутылочка 4, блестящая долька арбуза 2, факел 4.',
   'После сдачи в лагере появится Лекарь Мила. Она продаёт зелья лечения (9 меди) и регенерации (27 меди), молоко (27 меди), золотое яблоко (1 золотая), а также ночное зрение (18 меди) и огнестойкость (27 меди).'],
   'minecraft:glistering_melon_slice', [('minecraft:white_bed', 2), ('minecraft:milk_bucket', 2), ('minecraft:glass_bottle', 4), ('minecraft:glistering_melon_slice', 2), ('minecraft:torch', 4)], 80, '#healer', [('minecraft:glistering_melon_slice', 4)]),
 ('camp_smith', 'Кузница', [
   'Собери и держи в инвентаре (предметы не списываются): стол кузнеца 1, точильный камень 1, железный блок 1, уголь 8.',
   'После сдачи в лагере появится Кузнец Гром. Он куёт железную, алмазную и незеритовую броню на заказ за монеты и материалы (цены прежние).'],
   'minecraft:smithing_table', [('minecraft:smithing_table', 1), ('minecraft:grindstone', 1), ('minecraft:iron_block', 1), ('minecraft:coal', 8)], 90, '#smith', [('minecraft:iron_ingot', 4)]),
 ('camp_scribe', 'Библиотека', [
   'Собери и держи в инвентаре (предметы не списываются): стол зачарования 1, книжных полок 15, книги 8, перо 4, чернильный мешок 8, лазурит 16.',
   'После сдачи в лагере появится Писарь Ян. Он продаёт книги чар: 2 железа (Защита/Острота/Прочность/Эффективность/Сила/Невесомость II), 4 железа (III ступень, Огненный аспект I, Добыча II), 1 золото (IV ступень, Фортуна III, Добыча III, Шелковое касание I, Огненный аспект II, Шипы III), 2 золота (Скорость души II, Быстрая крадучесть II). Починка I — 3 золотые монеты.'],
   'minecraft:bookshelf', [('minecraft:enchanting_table', 1), ('minecraft:bookshelf', 15), ('minecraft:book', 8), ('minecraft:feather', 4), ('minecraft:ink_sac', 8), ('minecraft:lapis_lazuli', 16)], 100, '#scribe', [('minecraft:book', 4)]),
 ('camp_alchemist', 'Алхимическая мастерская', [
   'Собери и держи в инвентаре (предметы не списываются): варочная стойка 1, котёл 1, стеклянная бутылочка 8, незерский нарост 4, светопыль 4, огненный порошок 2.',
   'После сдачи в лагере появится Зельевар. Он продаёт чернила Iron\'s (общие 3 меди, необычные 9 меди, редкие 27 меди), эссенцию (18 меди), кровь (18 меди), пустые руны (6 меди) и руны стихий — от 3 меди до 1 золотой.'],
   'minecraft:brewing_stand', [('minecraft:brewing_stand', 1), ('minecraft:cauldron', 1), ('minecraft:glass_bottle', 8), ('minecraft:nether_wart', 4), ('minecraft:glowstone_dust', 4), ('minecraft:blaze_powder', 2)], 100, '#alchemist', [('irons_spellbooks:common_ink', 2)]),
 ('camp_cook', 'Походная кухня', [
   'Собери и держи в инвентаре (предметы не списываются): котелок 1, сковорода 1, разделочная доска 1, семена капусты 2, семена томатов 2, лук 2, томат 2, капуста 2, уголь 8.',
   'После сдачи в лагере появится Повар. Он продаёт семена и овощи Farmer\'s Delight (2–3 меди), готовые блюда (6–18 меди), блюда Nether\'s Delight (9–18 меди, 1 железо) и календарь (18 меди) с датчиком сезонов (2 железа).'],
   'farmersdelight:cooking_pot', [('farmersdelight:cooking_pot', 1), ('farmersdelight:skillet', 1), ('farmersdelight:cutting_board', 1), ('farmersdelight:cabbage_seeds', 2), ('farmersdelight:tomato_seeds', 2), ('farmersdelight:onion', 2), ('farmersdelight:tomato', 2), ('farmersdelight:cabbage', 2), ('minecraft:coal', 8)], 90, '#cook', [('farmersdelight:beef_stew', 1)]),
 ('camp_trainer', 'Тренировочная площадка', [
   'Собери и держи в инвентаре (предметы не списываются): боккен 1, деревянный длинный меч 1, мишени 2, стойки для брони 2, щит 1.',
   'После сдачи в лагере появится Наставник боя. Он продаёт книги навыков Epic Fight: Стойка и Уклонение — 2 железные, Движение — 3 железные, Пассивные — 4 железные, Личность — 1 золотая.'],
   'epicfight:bokken', [('epicfight:bokken', 1), ('epicfight:wooden_longsword', 1), ('minecraft:target', 2), ('minecraft:armor_stand', 2), ('minecraft:shield', 1)], 100, '#trainer', [('minecraft:cooked_beef', 4)]),
 ('camp_dragonkeeper', 'Драконий загон', [
   'Собери и держи в инвентаре (предметы не списываются): драконий корм 8, огненная смесь 1, ледяная смесь 1, громовая смесь 1 (Fire/Frost/Lightning Lily Mixture).',
   'После сдачи в лагере появится Драконовод. Он продаёт драконий корм (2 шт. — 3 меди, 8 шт. — 10 меди), смеси (9 меди) и амброзию (1 золотая). Драконью кровь он не продаёт.'],
   'iceandfire:dragon_meal', [('iceandfire:dragon_meal', 8), ('iceandfire:fire_stew', 1), ('iceandfire:frost_stew', 1), ('iceandfire:lightning_stew', 1)], 120, '#dragonkeeper', [('iceandfire:dragon_meal', 4)]),
]
for i, (key, title, desc, icon, tasks, xp, flag, items) in enumerate(camp):
    tasks_fmt = [item_task(key, it, cnt, idx=idx) for idx, (it, cnt) in enumerate(tasks)]
    q = mk(key, title, desc, icon, tasks_fmt, xp, deps=['tut_trade'], x=float((i % 5) * 3), y=float((i // 5) * 3), items=items,
           extra=[reward_cmd(key, f'/scoreboard players set {flag} darkrpg.camp 1')])
    CAMP.append(q)
write_chapter('camp.snbt', 'Улучшение лагеря', 'minecraft:lantern', 19, CAMP)

# ======================= 4. Last Guild (6) =======================
G = []
G.append(mk('lg_ash', 'Пепел у очага', [
  'Глава I. Последний очаг — всё, что осталось от ордена авантюристов.',
  'Разожги свой очаг: принеси или скрафти костёр и держи его в инвентаре. С этого начинается путь гильдии.',
  'Сюжет ведут книги и квесты. После этого квеста ночные события станут возможны — но только в глуши, не в лагере и не во сне.'],
  'minecraft:campfire', [item_task('lg_ash', 'minecraft:campfire', 1)], 50, None, x=0.0,
  items=[('minecraft:torch', 8)], extra=[reward_cmd('lg_ash', '/scoreboard players set {p} darkrpg.story 1')]))
G.append(mk('lg_supplies', 'Припасы гильдии', [
  'Для первых заказов нужны провизия и топливо.',
  'Собери и держи в инвентаре: 4 хлеба и 8 угля. Предметы не списываются.'],
  'minecraft:bread', [item_task('lg_supplies', 'minecraft:bread', 4, idx=0), item_task('lg_supplies', 'minecraft:coal', 8, idx=1)], 70, ['lg_ash'], x=2.0,
  items=[('minecraft:bread', 4)]))
G.append(mk('lg_defend', 'Защита деревень', [
  'Деревням не хватает защитников.',
  'Убей 5 зомби и 3 скелетов. Считаются убийства после открытия квеста.'],
  'minecraft:iron_sword', [kill_task('lg_defend', 'minecraft:zombie', 5, idx=0), kill_task('lg_defend', 'minecraft:skeleton', 3, idx=1)], 90, ['lg_supplies'], x=4.0,
  items=[('minecraft:iron_ingot', 2)]))
G.append(mk('lg_gear', 'Снаряжение для похода', [
  'Для дальних земель нужно надёжное оружие.',
  'Скрафти алмазный меч и держи его в инвентаре. Алмазную броню нельзя скрафтить — её заказывают у Кузнеца Грома в лагере за монеты и алмазы.'],
  'minecraft:diamond_sword', [item_task('lg_gear', 'minecraft:diamond_sword', 1)], 110, ['lg_defend'], x=6.0,
  items=[('minecraft:diamond', 1), ('minecraft:cooked_beef', 4)]))
G.append(mk('lg_map', 'Карта трёх корон', [
  'Земли вокруг принадлежали трём коронам: Северу, Вольным городам и Древнему пределу.',
  'Собери и держи в инвентаре компас и карту — они помогут не сбиться с пути.'],
  'minecraft:map', [item_task('lg_map', 'minecraft:compass', 1, idx=0), item_task('lg_map', 'minecraft:map', 1, idx=1)], 100, ['lg_defend'], x=6.0, y=2.0,
  items=[('minecraft:paper', 4)], copper=3))
G.append(mk('lg_crowns', 'На пороге трёх корон', [
  'Гильдия снова заявляет о себе.',
  'Подними знамя: скрафти белое знамя и держи его в инвентаре. Впереди три короны — Север, Вольные города и Древний предел.',
  'Короны ждут в своих землях: ищи обелиски и держи путь по карте.'],
  'minecraft:white_banner', [item_task('lg_crowns', 'minecraft:white_banner', 1)], 120, ['lg_gear', 'lg_map'], x=8.0,
  items=[('minecraft:iron_ingot', 2)], extra=[reward_cmd('lg_crowns', '/scoreboard players set {p} darkrpg.story 2')]))
write_chapter('last_guild.snbt', 'Последняя гильдия', 'minecraft:campfire', 2, G)

# ======================= 5. Three Crowns (6) =======================
C = []
crowns = [
 ('north', 'Северная корона', 'minecraft:snowball',
  'Север — это уменьшение Z (на F3: «Towards negative Z»). Северо-восток (x>1500, z<-1500) тоже относится к Северу.',
  'Отправляйся в студёные земли Севера (z < -1500). Квест зачтётся, когда ты окажешься в землях короны.',
  (0, -64, -5000, 10000, 384, 3500),
  [('minecraft:leather', 4)], ('Заказ Северной короны', 'Лордам Севера нужны уголь для очагов и кожа для тёплой одежды.', 'minecraft:coal',
   [('minecraft:coal', 8), ('minecraft:leather', 4)], [('minecraft:cooked_beef', 4)])),
 ('east', 'Вольные города', 'minecraft:gold_ingot',
  'Восток — это увеличение X (x > 1500).',
  'Отправляйся на восток в земли торговых городов (x > 1500). Квест зачтётся, когда ты окажешься в землях короны.',
  (1500, -64, -1500, 3500, 384, 6500),
  [('minecraft:bread', 8)], ('Заказ Вольных городов', 'Купеческим домам нужен хлеб для караванов и железо для охраны.', 'minecraft:bread',
   [('minecraft:bread', 8), ('minecraft:iron_ingot', 4)], [('minecraft:iron_ingot', 2)])),
 ('west', 'Древний предел', 'minecraft:oak_sapling',
  'Запад — это уменьшение X (x < -1500).',
  'Отправляйся на запад в леса и руины (x < -1500). Квест зачтётся, когда ты окажешься в землях короны.',
  (-5000, -64, -1500, 3500, 384, 6500),
  [('minecraft:oak_sapling', 2), ('minecraft:paper', 4)], ('Заказ Древнего предела', 'Древнему пределу нужны дубовые брёвна и изумруды для алтарей.', 'minecraft:oak_log',
   [('minecraft:oak_log', 8), ('minecraft:emerald', 2)], [('minecraft:paper', 8)])),
]
for idx, (cid, title, icon, geo, taskdesc, loc, entry_items, order) in enumerate(crowns):
    y = float(idx * 3)
    entry_key = 'crown_entry_' + cid
    C.append(mk(entry_key, title, ['Глава II. Три короны.', geo, taskdesc, 'За службу короне — заказы и награды; три короны вместе откроют путь к наследию ордена.'],
               icon, [loc_task(entry_key, *loc, idx=0)], 100, ['lg_crowns'], x=0.0, y=y, items=entry_items))
    okey = 'crown_order_' + cid
    otitle, odesc, oicon, otasks, orewards = order
    C.append(mk(okey, otitle, ['Глава II. Три короны.', odesc, 'Собери и держи в инвентаре — предметы не списываются.', 'Заказы всех трёх корон откроют «Наследие ордена».'],
               oicon, [item_task(okey, it, cnt, idx=ii) for ii, (it, cnt) in enumerate(otasks)], 130, [entry_key], x=2.0, y=y,
               items=orewards, copper=4, extra=[reward_cmd(okey, '/scoreboard players set {p} darkrpg.story 3')]))
write_chapter('three_crowns.snbt', 'Три короны', 'minecraft:white_banner', 3, C)

# ======================= 6. Legacy (4) =======================
L = []
L.append(mk('leg_breath', 'Дыхание дракона', [
  'Глава III. Наследие ордена.',
  'Дракон дышит только в бою. Возьми пустые стеклянные бутылки и собери дыхание дракона, пока он дышит (ПКМ бутылкой по облаку).',
  'Держи дыхание в инвентаре — задача проверит его наличие.'],
  'minecraft:dragon_breath', [item_task('leg_breath', 'minecraft:dragon_breath', 1)], 180,
  ['crown_order_north', 'crown_order_east', 'crown_order_west'], x=0.0,
  items=[('coinsje:gold_coin', 1), ('minecraft:cooked_beef', 4)],
  extra=[reward_cmd('leg_breath', '/scoreboard players set {p} darkrpg.story 4')]))
L.append(mk('leg_shards', 'Осколки Края', [
  'Край полон странных плодов и жемчуга.',
  'Собери и держи в инвентаре 8 плодов хоруса и 8 жемчужин Края.'],
  'minecraft:chorus_fruit', [item_task('leg_shards', 'minecraft:chorus_fruit', 8, idx=0), item_task('leg_shards', 'minecraft:ender_pearl', 8, idx=1)], 150, ['leg_breath'], x=2.0,
  items=[('minecraft:diamond', 2)]))
L.append(mk('leg_egg', 'Яйцо дракона', [
  'Дракон Края охраняет последнюю тайну ордена.',
  'Победи дракона Края и забери его яйцо. Достижение засчитается, когда яйцо окажется у тебя в инвентаре.'],
  'minecraft:dragon_egg', [adv_task('leg_egg', 'darkrpg:legacy/dragon_egg')], 200, ['leg_shards'], x=4.0,
  items=[('coinsje:gold_coin', 1), ('iceandfire:dragon_meal', 4)]))
L.append(mk('leg_final', 'Наследие ордена', [
  'Ты прошёл путь от костра до врат Края. Собери всё воедино.',
  'Нажми галочку в задании, чтобы завершить историю: титул, клинок «Последнего очага» и книга «Последние слова» появятся в награде.',
  'Три короны признали гильдию, а её пламя больше не погаснет.'],
  'minecraft:dragon_egg', [check_task('leg_final')], 250, ['leg_egg'], x=6.0,
  items=[('coinsje:gold_coin', 3)],
  extra=[reward_cmd('leg_final', '/function darkrpg:story/finale_end'),
         reward_cmd('leg_final', '/scoreboard players set {p} darkrpg.story 5', idx=1)]))
write_chapter('legacy.snbt', 'Наследие ордена', 'minecraft:dragon_egg', 4, L)

# ======================= 7. Ice and Fire (10) =======================
IF = []
IF.append(mk('if_bones', 'Кости и чешуя', [
  'Драконы Ice and Fire — одни из самых опасных существ мира. Ice and Fire не ослаблен: урон, разрушение блоков и дальность поиска такие же, как в моде.',
  'Добудь 4 кости дракона (падают с драконов и драконьих скелетов в пустошах).'],
  'iceandfire:dragonbone', [item_task('if_bones', 'iceandfire:dragonbone', 4)], 100, ['lg_gear'], x=0.0,
  items=[('minecraft:cooked_beef', 4)]))
IF.append(mk('if_egg', 'Яйцо дракона', [
  'Найди яйцо дракона в логове или получи своё.',
  'Помести яйцо в мир при подходящей температуре (огонь для огненного, холод для ледяного) и дождись вылупления.'],
  'iceandfire:dragonegg_red', [adv_task('if_egg', 'iceandfire:dragon_egg')], 120, ['if_bones'], x=2.0,
  items=[('iceandfire:dragon_meal', 4)]))
IF.append(mk('if_stage3', 'Дракон до 3-й стадии', [
  'Вырасти своего дракона. Стадии идут по возрасту: 1–2 детёныш, 3–4 подросток, 5 взрослый.',
  'Дракон должен находиться рядом с тобой и прожить достаточно дней. Корми его драконьим кормом.'],
  'iceandfire:dragon_meal', [adv_task('if_stage3', 'darkrpg:iceandfire/dragon_stage3')], 150, ['if_egg'], x=4.0,
  items=[('iceandfire:dragon_meal', 8)]))
IF.append(mk('if_stage5', 'Дракон до 5-й стадии', [
  'Взрослый дракон 5-й стадии — грозная сила.',
  'Дождись, пока твой дракон проживёт достаточно дней и достигнет 5-й стадии.'],
  'iceandfire:dragon_horn_fire', [adv_task('if_stage5', 'darkrpg:iceandfire/dragon_stage5')], 220, ['if_stage3'], x=6.0,
  items=[('iceandfire:ambrosia', 1)]))
IF.append(mk('if_tame', 'Приручить дракона', [
  'Приручи дракона: корми его драконьим кормом, пока он не станет ручным.',
  'Прирученный дракон не вызывает предупреждение «Дракон рядом!».'],
  'iceandfire:dragon_flute', [adv_task('if_tame', 'darkrpg:iceandfire/tame_dragon')], 150, ['if_egg'], x=4.0, y=2.0,
  items=[('iceandfire:dragon_meal', 8)]))
IF.append(mk('if_kill_fire', 'Огненный дракон', ['Убей огненного дракона.'], 'iceandfire:fire_dragon_heart',
  [kill_task('if_kill_fire', 'iceandfire:fire_dragon', 1)], 200, ['if_tame'], x=6.0, y=2.0,
  items=[('iceandfire:dragon_meal', 4), ('coinsje:gold_coin', 1)]))
IF.append(mk('if_kill_ice', 'Ледяной дракон', ['Убей ледяного дракона.'], 'iceandfire:ice_dragon_heart',
  [kill_task('if_kill_ice', 'iceandfire:ice_dragon', 1)], 200, ['if_tame'], x=6.0, y=3.0,
  items=[('iceandfire:dragon_meal', 4), ('coinsje:gold_coin', 1)]))
IF.append(mk('if_kill_lightning', 'Громовой дракон', ['Убей громового дракона.'], 'iceandfire:lightning_dragon_heart',
  [kill_task('if_kill_lightning', 'iceandfire:lightning_dragon', 1)], 200, ['if_tame'], x=6.0, y=4.0,
  items=[('iceandfire:dragon_meal', 4), ('coinsje:gold_coin', 1)]))
IF.append(mk('if_trio', 'Повелитель трёх стихий', [
  'Ты бросил вызов всем трём драконьим стихиям и победил.',
  'Отдельная награда за победу над огненным, ледяным и громовым драконами.'],
  'iceandfire:dragon_skull_fire',
  [kill_task('if_trio', 'iceandfire:fire_dragon', 1, idx=0), kill_task('if_trio', 'iceandfire:ice_dragon', 1, idx=1), kill_task('if_trio', 'iceandfire:lightning_dragon', 1, idx=2)],
  250, ['if_kill_fire', 'if_kill_ice', 'if_kill_lightning'], x=8.0, y=3.0,
  items=[('iceandfire:dragon_meal', 8), ('coinsje:gold_coin', 2)]))
IF.append(mk('if_steel', 'Драконья сталь', [
  'Драконья сталь — вершина кузнечного дела Ice and Fire.',
  'Выкуй слиток драконьей стали в драконьей кузне (нужны кровь, кости и сердце дракона).'],
  'iceandfire:dragonsteel_fire_ingot', [item_task('if_steel', 'iceandfire:dragonsteel_fire_ingot', 1)], 200, ['if_trio'], x=10.0, y=3.0,
  items=[('coinsje:gold_coin', 1)]))
write_chapter('ice_and_fire.snbt', 'Ice and Fire: драконы', 'iceandfire:dragonegg_red', 5, IF)

# ======================= 8. Traveler's Backpack (4) =======================
TB = []
TB.append(mk('tb_backpack', 'Рюкзак путешественника', [
  'Создай спальник (3 шерсти), два бака (стекло и железо) и стандартный рюкзак Traveler\'s Backpack (кожа, нитки, сундук).',
  'Рюкзак надевается в слот Curios на спине. Внутри — вместительное хранилище, слоты инструментов, сетка крафта и спальник.',
  'Спальник позволяет спать в дороге, но не меняет точку возрождения.'],
  'travelersbackpack:standard', [item_task('tb_backpack', 'travelersbackpack:standard', 1)], 80, ['tut_sleep'], x=0.0,
  items=[('minecraft:bread', 4)]))
TB.append(mk('tb_sleep', 'Спальник в дороге', [
  'Поспи в спальнике рюкзака (кнопка в интерфейсе надетого рюкзака) или в обычной кровати.',
  'Это минимум второй ночлег по счёту: первый был в обучении.'],
  'travelersbackpack:black_sleeping_bag', [stat_task('tb_sleep', 'minecraft:sleep_in_bed', 2)], 60, ['tb_backpack'], x=2.0,
  items=[('minecraft:torch', 8)]))
TB.append(mk('tb_hose', 'Фляга и шланг', [
  'В рюкзаке есть бак для воды, лавы и зелий.',
  'Создай шланг (Hose) и набери воды в бак через режим всасывания.'],
  'travelersbackpack:hose', [item_task('tb_hose', 'travelersbackpack:hose', 1)], 80, ['tb_backpack'], x=2.0, y=2.0,
  items=[('minecraft:iron_ingot', 2)]))
TB.append(mk('tb_upgrade', 'Улучшения рюкзака', [
  'В рюкзак ставятся улучшения: бак, верстак, печь, сбор добычи, магнит и другие.',
  'Создай любое улучшение (например, «Улучшение Верстака») и вставь его в слот улучшений рюкзака.'],
  'travelersbackpack:crafting_upgrade', [item_task('tb_upgrade', 'travelersbackpack:crafting_upgrade', 1)], 100, ['tb_backpack'], x=2.0, y=4.0,
  copper=3))
write_chapter('travelers_backpack.snbt', "Traveler's Backpack", 'travelersbackpack:standard', 6, TB)

print('quests written: tutorial', len(T), 'adventurer', len(A), 'camp', len(CAMP), 'last_guild', len(G), 'crowns', len(C), 'legacy', len(L), 'if', len(IF), 'bp', len(TB), 'total', len(T)+len(A)+len(CAMP)+len(G)+len(C)+len(L)+len(IF)+len(TB))

# ======================= chapter order numbers =======================
# Final order plan: tutorial 0, adventurer 1, story 2-4, ice&fire 5, backpack 6, mods 7-18, camp 19
order_map = {
    'tutorial.snbt': 0, 'adventurer.snbt': 1, 'last_guild.snbt': 2, 'three_crowns.snbt': 3, 'legacy.snbt': 4,
    'ice_and_fire.snbt': 5, 'travelers_backpack.snbt': 6,
    'spellbooks.snbt': 7, 'mowzies.snbt': 8, 'cataclysm.snbt': 9, 'deeperdarker.snbt': 10, 'alexsmobs.snbt': 11,
    'malum.snbt': 12, 'graveyard.snbt': 13, 'bomd.snbt': 14, 'farmersdelight.snbt': 15, 'nethersdelight.snbt': 16,
    'simplyswords.snbt': 17, 'epicknights.snbt': 18, 'camp.snbt': 19,
}
for fn, order in order_map.items():
    p = os.path.join(QDIR, fn)
    if not os.path.exists(p):
        continue
    s = io.open(p, encoding='utf-8').read()
    s2 = re.sub(r'order_index:\s*\d+', f'order_index: {order}', s, count=1)
    if s2 != s:
        with io.open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(s2)

print('quests written: tutorial', len(T), 'adventurer', len(A), 'camp', len(CAMP), 'total', len(T) + len(A) + len(CAMP))
