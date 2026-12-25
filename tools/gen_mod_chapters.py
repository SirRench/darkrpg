# -*- coding: utf-8 -*-
"""Regenerate 12 mod chapters: 1 intro 'С чего начать' each (no tutorial deps) + revised 44 quests.
Preserves existing chapter id/title/order and quest ids."""
import os, io, re, json, hashlib, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
QDIR = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg', 'config', 'ftbquests', 'quests', 'chapters')

def hid(key):
    return hashlib.md5(('darkrpg:' + key).encode('utf-8')).hexdigest().upper()[:16]

def j(s): return json.dumps(s, ensure_ascii=False)

def render_quest(q):
    lines = []
    if q.get('deps'):
        lines.append('\t\t\tdependencies: ' + json.dumps(q['deps']))
    lines.append('\t\t\tdescription: [')
    for d in q['desc']:
        lines.append('\t\t\t\t' + j(d))
    lines.append('\t\t\t]')
    lines.append('\t\t\ticon: ' + j(q['icon']))
    lines.append('\t\t\tid: ' + j(q['id']))
    lines.append('\t\t\trewards: [')
    rl = []
    for r in q['rewards']:
        if r[0] == 'xp':
            d = {'id': r[1], 'type': 'xp', 'xp': r[2]}
        elif r[0] == 'item':
            d = {'count': r[3], 'id': r[1], 'item': r[2], 'type': 'item'}
        elif r[0] == 'command':
            d = {'auto': 'invisible', 'command': r[2], 'elevate_perms': True, 'exclude_from_claim_all': True,
                 'id': r[1], 'silent': True, 'type': 'command'}
        else: raise ValueError(r)
        rl.append('\t\t\t\t{\n' + '\n'.join('\t\t\t\t\t' + f'{k}: ' + (j(v) if isinstance(v, str) else str(v)) for k, v in d.items()) + '\n\t\t\t\t}')
    lines.append(',\n'.join(rl))
    lines.append('\t\t\t]')
    lines.append('\t\t\ttasks: [')
    tl = []
    for t in q['tasks']:
        parts = []
        if t[0] == 'item':
            parts.append(f'count: {t[3]}L')
            parts.append(f'id: {j(t[1])}')
            parts.append(f'item: {j(t[2])}')
            parts.append('type: "item"')
        elif t[0] == 'check':
            parts.append(f'id: {j(t[1])}')
            parts.append('type: "checkmark"')
        else:
            raise ValueError(t)
        tl.append('{\n\t\t\t\t' + '\n\t\t\t\t'.join(parts) + '\n\t\t\t}')
    lines.append(',\n'.join(tl))
    lines.append('\t\t\t]')
    lines.append('\t\t\ttitle: ' + j(q['title']))
    lines.append(f"\t\t\tx: {q['x']}d")
    lines.append(f"\t\t\ty: {q['y']}d")
    return '\t\t{\n' + '\n'.join(lines) + '\n\t\t}'

def build_quest(qid, title, desc, icon, tasks, xp, rewards_items, deps=None, x=0.0, y=0.0, copper=0):
    tasks_fmt = []
    for i, t in enumerate(tasks):
        tid = hid(f'mod:{qid}:t{i}')
        if t[0] == 'item':
            tasks_fmt.append(('item', tid, t[1], t[2]))
        elif t[0] == 'check':
            tasks_fmt.append(('check', tid))
    rewards = [('xp', hid(f'mod:{qid}:rxp'), xp)]
    items = list(rewards_items or [])
    if copper:
        items.append(('coinsje:copper_coin', copper))
    for i, (it, cnt) in enumerate(items):
        rewards.append(('item', hid(f'mod:{qid}:rit{i}'), it, cnt))
    return {'id': qid, 'title': title, 'desc': desc, 'icon': icon, 'tasks': tasks_fmt, 'rewards': rewards,
            'deps': deps or [], 'x': float(x), 'y': float(y)}

def write_chapter(fn, title, icon, order, chapter_id, quests):
    out = ['{', '\tdefault_hide_dependency_lines: false', '\tdefault_quest_shape: "circle"',
           f'\tfilename: {j(fn[:-5])}', '\tgroup: ""', f'\ticon: {j(icon)}', f'\tid: {j(chapter_id)}',
           f'\torder_index: {order}', '\tquest_links: [ ]', '\tquests: [',
           ',\n'.join(render_quest(q) for q in quests), '\t]', f'\ttitle: {j(title)}', '}']
    with io.open(os.path.join(QDIR, fn), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')

CHAPTERS = []

def chapter(fn, icon, intro_desc, intro_rewards, quests):
    CHAPTERS.append((fn, icon, intro_desc, intro_rewards, quests))

# ---------- alexsmobs ----------
chapter('alexsmobs.snbt', 'alexsmobs:animal_dictionary',
 'Alex\'s Mobs добавляет десятки реальных и фантастических животных: от птиц и жуков до огромных существ. Начни с «Книги зверей» (Animal Dictionary): она подсказывает повадки, приманки, места обитания и дроп. Животных ищи в подходящих биомах, а незнакомых существ не трогай без нужды. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('alexsmobs:animal_dictionary', 1)],
 [
  build_quest('0B77B8AA0AD9D239', 'Книга зверей',
   ['«Книга зверей» — твой путеводитель по существам Alex\'s Mobs.', 'Держи книгу в инвентаре.'],
   'alexsmobs:animal_dictionary', [('item', 'alexsmobs:animal_dictionary', 1)], 60, [('minecraft:bread', 2)], ['INTRO']),
  build_quest('7A4D57C29062C6C1', 'Перья и мех',
   ['Собери 2 шкуры медведя и 2 пера бегунка. Держи их в инвентаре.'],
   'alexsmobs:bear_fur', [('item', 'alexsmobs:bear_fur', 2), ('item', 'alexsmobs:roadrunner_feather', 2)], 90, [('minecraft:leather', 2)], []),
  build_quest('7766B9DBE32EE17B', 'Ботинки бегунка',
   ['Создай ботинки бегунка (Roadrunner Boots) и держи их в инвентаре.'],
   'alexsmobs:roadrunner_boots', [('item', 'alexsmobs:roadrunner_boots', 1)], 110, [('minecraft:cooked_beef', 2)], ['7A4D57C29062C6C1']),
  build_quest('4531ACE04A14FCB8', 'Огненный вдох',
   ['Добудь бутылку с лавой (Lava Bottle) и держи её в инвентаре.'],
   'alexsmobs:lava_bottle', [('item', 'alexsmobs:lava_bottle', 1)], 130, [], ['7766B9DBE32EE17B'], copper=4),
 ])

# ---------- bomd ----------
chapter('bomd.snbt', 'bosses_of_mass_destruction:soul_star',
 'Bosses of Mass Destruction добавляет мощных боссов с аренами и уникальными трофеями: Ночной Лич, Игнис, Обсидиановый голем, Пустотный цветок. Боссы требуют подготовки: возьми броню, еду, зелья и запасное оружие. Трофеи боссов — редкие материалы для крафта. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('minecraft:cooked_beef', 4)],
 [
  build_quest('6011B01ACC72C102', 'Звезда души',
   ['Победи Ночного Лича в его подземелье и добудь Звезду души. Держи трофей в инвентаре.'],
   'bosses_of_mass_destruction:soul_star', [('item', 'bosses_of_mass_destruction:soul_star', 1)], 180, [], [], copper=0),
  build_quest('7E0503A366597174', 'Пылающее око',
   ['Добудь Пылающее око из огненного подземелья и держи его в инвентаре.'],
   'bosses_of_mass_destruction:blazing_eye', [('item', 'bosses_of_mass_destruction:blazing_eye', 1)], 190, [], []),
  build_quest('3FC675567CB259B1', 'Обсидиановое сердце',
   ['Победи обсидианового голема и добудь его сердце. Держи сердце в инвентаре.'],
   'bosses_of_mass_destruction:obsidian_heart', [('item', 'bosses_of_mass_destruction:obsidian_heart', 1)], 210, [], []),
  build_quest('45F1C6BA23F1A95D', 'Пустотный шип',
   ['Добудь Пустотный шип в пустотном измерении и держи его в инвентаре.'],
   'bosses_of_mass_destruction:void_thorn', [('item', 'bosses_of_mass_destruction:void_thorn', 1)], 240, [], ['3FC675567CB259B1']),
 ])

# ---------- cataclysm ----------
chapter('cataclysm.snbt', 'cataclysm:enderite_ingot',
 'L_Ender\'s Cataclysm добавляет опасные структуры и мощных боссов: Незеритовый колосс, Игнис, Левиафан, Древний остаток и других. Начни с железа или алмазов, зелий и еды; структуры ищи в пустынях, океанах, Нижнем мире и подземельях. У боссов есть фазы и предсказуемые атаки — уклоняйся, блокируй и бей в окна. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('minecraft:cooked_beef', 4)],
 [
  build_quest('0C6945479BB9E70A', 'Следы катастрофы',
   ['Древний металл — редкий сплав из подземелий Cataclysm.', 'Собери 2 слитка древнего металла и держи их в инвентаре.'],
   'cataclysm:ancient_metal_ingot', [('item', 'cataclysm:ancient_metal_ingot', 2)], 100, [('minecraft:cooked_beef', 4)], ['INTRO']),
  build_quest('1E4C58062806979D', 'Витерит',
   ['Витерит выковывают из материалов свирепых боссов.', 'Добудь 1 слиток витерита и держи его в инвентаре.'],
   'cataclysm:witherite_ingot', [('item', 'cataclysm:witherite_ingot', 1)], 140, [('minecraft:experience_bottle', 4)], ['0C6945479BB9E70A']),
  build_quest('0FD5E6AD1AD16501', 'Эндерит',
   ['Эндерит — металл глубин Края и Cataclysm.', 'Добудь 1 слиток эндерита и держи его в инвентаре.'],
   'cataclysm:enderite_ingot', [('item', 'cataclysm:enderite_ingot', 1)], 200, [], [], copper=0),
  build_quest('01AC0F22A25692A2', 'Оружие боссов',
   ['Добудь одну из реликвий боссов Cataclysm (например, Адскую кузню — Infernal Forge) и держи её в инвентаре.'],
   'cataclysm:infernal_forge', [('item', 'cataclysm:infernal_forge', 1)], 220, [('minecraft:experience_bottle', 4)], []),
 ])

# ---------- deeperdarker ----------
chapter('deeperdarker.snbt', 'deeperdarker:heart_of_the_deep',
 'Deeper and Darker расширяет Глубинную тьму: Изнанку, скалк-мобов, эхо-осколки и снаряжение Хранителя. Начни с древнего города под землёй: найди портал в Изнанку, возьми факелы, еду и блоки. Скалк-мобы слышат шаги, а Хранитель смертельно опасен. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('minecraft:torch', 8)],
 [
  build_quest('460ABA2B50B8048A', 'Сердце глубин',
   ['Добудь Сердце глубин в Изнанке и держи его в инвентаре.'],
   'deeperdarker:heart_of_the_deep', [('item', 'deeperdarker:heart_of_the_deep', 1)], 100, [('minecraft:cooked_beef', 4)], ['INTRO']),
  build_quest('43D2ABD9FB59856C', 'Резонариум',
   ['Собери 4 резонариума — сплава Изнанки. Держи их в инвентаре.'],
   'deeperdarker:resonarium', [('item', 'deeperdarker:resonarium', 4)], 120, [('minecraft:iron_ingot', 2)], ['460ABA2B50B8048A']),
  build_quest('3A15DC5BF34D4456', 'Ботинки Хранителя',
   ['Создай резонариумовые ботинки — часть брони Хранителя — и держи их в инвентаре.'],
   'deeperdarker:resonarium_boots', [('item', 'deeperdarker:resonarium_boots', 1)], 140, [('deeperdarker:resonarium', 2)], ['43D2ABD9FB59856C']),
  build_quest('61EF1660F50F5DE1', 'Усиленный осколок',
   ['Добудь усиленный эхо-осколок и держи его в инвентаре.'],
   'deeperdarker:reinforced_echo_shard', [('item', 'deeperdarker:reinforced_echo_shard', 1)], 150, [('minecraft:echo_shard', 2)], []),
 ])

# ---------- epicknights ----------
chapter('epicknights.snbt', 'magistuarmory:steel_ingot',
 'Epic Knights — средневековое снаряжение: латы, шлемы, щиты и оружие разных школ и стилей. Начни с железа и кожи: крафть базовые вещи, затем переходи к стали. Тяжёлая броня даёт защиту, лёгкая — скорость; рецепты смотри в JEI. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('minecraft:iron_ingot', 2)],
 [
  build_quest('7CB4C71DD23FCFB6', 'Сталь',
   ['Сплавы и сталь — основа снаряжения Epic Knights.', 'Добудь 1 слиток стали и держи его в инвентаре.'],
   'magistuarmory:steel_ingot', [('item', 'magistuarmory:steel_ingot', 1)], 90, [('minecraft:coal', 8)], ['INTRO']),
  build_quest('61C83265DC883394', 'Стальной меч',
   ['Скрафти стальной короткий меч и держи его в инвентаре.'],
   'magistuarmory:steel_shortsword', [('item', 'magistuarmory:steel_shortsword', 1)], 110, [('minecraft:iron_ingot', 2)], ['7CB4C71DD23FCFB6']),
  build_quest('7608F9A8D433EABD', 'Стальной щит',
   ['Скрафти стальной щит-нагреватель (Heater Shield) и держи его в инвентаре.'],
   'magistuarmory:steel_heatershield', [('item', 'magistuarmory:steel_heatershield', 1)], 130, [('minecraft:iron_ingot', 2)], ['61C83265DC883394']),
 ])

# ---------- farmersdelight ----------
chapter('farmersdelight.snbt', 'farmersdelight:tomato',
 'Farmer\'s Delight добавляет готовку, разделку и новые блюда. Начни с разделочной доски, ножа и котелка или сковороды: разделывай мясо и овощи, готовь на плите и в котелке. Сытая еда даёт больше насыщения и бонусы; семена и рецепты смотри в JEI. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('farmersdelight:tomato_seeds', 2), ('farmersdelight:cabbage_seeds', 2)],
 [
  build_quest('6BCDE7F77FF0EC73', 'Огород',
   ['Посади и собери томаты, капусту и лук. Держи по 2 овоща в инвентаре.'],
   'farmersdelight:tomato', [('item', 'farmersdelight:tomato', 2), ('item', 'farmersdelight:cabbage', 2), ('item', 'farmersdelight:onion', 2)], 80, [('minecraft:bone_meal', 6)], ['INTRO']),
  build_quest('78B3A97CE89A45F0', 'Молоко и яйца',
   ['Сделай 2 бутылки молока и приготовь 2 жареных яйца. Держи их в инвентаре.'],
   'farmersdelight:milk_bottle', [('item', 'farmersdelight:milk_bottle', 2), ('item', 'farmersdelight:fried_egg', 2)], 100, [('minecraft:egg', 4)], ['INTRO']),
  build_quest('2555A8284E4A857B', 'Томатный соус',
   ['Свари томатный соус и держи его в инвентаре.'],
   'farmersdelight:tomato_sauce', [('item', 'farmersdelight:tomato_sauce', 1)], 110, [('minecraft:cooked_beef', 2)], ['78B3A97CE89A45F0']),
 ])

# ---------- graveyard ----------
chapter('graveyard.snbt', 'graveyard:dark_iron_ingot',
 'The Graveyard добавляет проклятые структуры, нежить и тёмное железо. Начни с поиска проклятых земель и руин; запасись факелами, едой и оружием. Тёмное железо встречается в проклятых структурах, а костяной кинжал и саркофаг пригодятся в бою и быту. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('minecraft:torch', 8)],
 [
  build_quest('5F26F66CF3FAD91F', 'Тёмное железо',
   ['Тёмное железо встречается в проклятых структурах Graveyard.', 'Собери 2 слитка и держи их в инвентаре.'],
   'graveyard:dark_iron_ingot', [('item', 'graveyard:dark_iron_ingot', 2)], 90, [('minecraft:iron_ingot', 2)], ['INTRO']),
  build_quest('39D1948335B1453F', 'Кинжал из кости',
   ['Создай костяной кинжал и держи его в инвентаре.'],
   'graveyard:bone_dagger', [('item', 'graveyard:bone_dagger', 1)], 100, [('minecraft:bone', 4)], ['INTRO']),
  build_quest('7EC10D3669A3D94C', 'Саркофаг',
   ['Создай саркофаг — он пригодится в проклятых землях. Держи его в инвентаре.'],
   'graveyard:sarcophagus', [('item', 'graveyard:sarcophagus', 1)], 120, [('minecraft:iron_ingot', 2)], ['39D1948335B1453F']),
 ])

# ---------- malum ----------
chapter('malum.snbt', 'malum:arcane_charcoal',
 'Malum — тёмная магия душ, духов и тотемов. Начни с тайного угля и духов стихий: собирай души, строй алтари и тотемы. Души — главный ресурс, не трать их бездумно; рецепты и цепочки крафта смотри в JEI. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('malum:arcane_charcoal', 1)],
 [
  build_quest('5AC6E5DBFD48ED08', 'Тайный уголь',
   ['Тайный уголь — основа тёмной магии Malum.', 'Собери 2 куска тайного угля и держи их в инвентаре.'],
   'malum:arcane_charcoal', [('item', 'malum:arcane_charcoal', 2)], 80, [('minecraft:coal', 8)], ['INTRO']),
  build_quest('14A97CC5B4E408D1', 'Духи стихий',
   ['Собери духов воздуха и воды для алтаря и держи их в инвентаре.'],
   'malum:aerial_spirit', [('item', 'malum:aerial_spirit', 1), ('item', 'malum:aqueous_spirit', 1)], 100, [('minecraft:lapis_lazuli', 4)], ['INTRO']),
  build_quest('1BDCC63EA51C635A', 'Алхимическая известь',
   ['Создай 2 порции алхимической извести (Alchemical Calx) и держи их в инвентаре.'],
   'malum:alchemical_calx', [('item', 'malum:alchemical_calx', 2)], 120, [('minecraft:experience_bottle', 3)], ['14A97CC5B4E408D1']),
  build_quest('3FD3F903C3096642', 'Алхимический импульс',
   ['Добудь алхимический импульс — ключ к продвинутым ритуалам. Держи его в инвентаре.'],
   'malum:alchemical_impetus', [('item', 'malum:alchemical_impetus', 1)], 140, [('minecraft:experience_bottle', 4)], ['1BDCC63EA51C635A']),
 ])

# ---------- mowzies ----------
chapter('mowzies.snbt', 'mowziesmobs:wrought_axe',
 'Mowzie\'s Mobs — коллекция ярких боссов и существ: Умвути, Морозная пасть, Феррус, Нага, Тонгби-скульптор и другие. Начни с изучения биомов и телеграфов атак; к боссам выходи с хорошей бронёй, едой и зельями. С боссов падают уникальные трофеи. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('minecraft:cooked_beef', 4)],
 [
  build_quest('1F30EA2E5958C2EF', 'Семя фолиаата',
   ['Добудь семя фолиаата и держи его в инвентаре.'],
   'mowziesmobs:foliaath_seed', [('item', 'mowziesmobs:foliaath_seed', 1)], 90, [('minecraft:bone_meal', 4)], ['INTRO']),
  build_quest('1B002894ADDAB19D', 'Яд и дротики',
   ['Собери 4 дротика для духового ружья и держи их в инвентаре.'],
   'mowziesmobs:dart', [('item', 'mowziesmobs:dart', 4)], 100, [('minecraft:arrow', 8)], ['1F30EA2E5958C2EF']),
  build_quest('4A16E3238E2A21B4', 'Топор тысячи металлов',
   ['Осиль Железного Ветряка и добудь его топор. Держи топор в инвентаре.'],
   'mowziesmobs:wrought_axe', [('item', 'mowziesmobs:wrought_axe', 1)], 180, [('coinsje:iron_coin', 2)], ['1B002894ADDAB19D']),
  build_quest('5C16FCE5F7B3375E', 'Лик Солнца',
   ['Победи Умвути и добудь его Лик Солнца. Держи трофей в инвентаре.'],
   'mowziesmobs:sol_visage', [('item', 'mowziesmobs:sol_visage', 1)], 230, [('minecraft:cooked_beef', 4)], ['4A16E3238E2A21B4']),
 ])

# ---------- nethersdelight ----------
chapter('nethersdelight.snbt', 'nethersdelight:nether_skewer',
 'Nether\'s Delight добавляет адскую кухню: тесаки, коптильни и блюда из хоглинов и лавомерок. Начни с похода в Нижний мир за мясом хоглинов; готовь в котелке и на сковороде. Ингредиенты ищи в Нижнем мире, рецепты — в JEI. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('nethersdelight:hoglin_loin', 2)],
 [
  build_quest('273181101DAF782C', 'Охота в Нижнем мире',
   ['Добудь 4 куска мяса хоглина в Нижнем мире и держи их в инвентаре.'],
   'nethersdelight:hoglin_loin', [('item', 'nethersdelight:hoglin_loin', 4)], 90, [('nethersdelight:hoglin_ear', 2)], ['INTRO']),
  build_quest('5C06363097B9D45F', 'Шашлык',
   ['Приготовь 2 шашлыка (Nether Skewer) и держи их в инвентаре.'],
   'nethersdelight:nether_skewer', [('item', 'nethersdelight:nether_skewer', 2)], 100, [('nethersdelight:magma_gelatin', 1)], ['273181101DAF782C']),
  build_quest('6EE96FC80C3FEC24', 'Пир на огне',
   ['Приготовь жареного страйдера и держи его в инвентаре.'],
   'nethersdelight:grilled_strider', [('item', 'nethersdelight:grilled_strider', 1)], 120, [('minecraft:experience_bottle', 2)], ['5C06363097B9D45F']),
 ])

# ---------- simplyswords ----------
chapter('simplyswords.snbt', 'simplyswords:iron_longsword',
 'Simply Swords добавляет десятки уникальных мечей и видов оружия с особыми способностями; многие клинки активируются правой кнопкой мыши. Начни с железного оружия, затем ищи руны и уникальные клинки в сундуках и с врагов. Следи за кулдауном способности оружия. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('minecraft:iron_ingot', 2)],
 [
  build_quest('6EB54AE3F7E4CCBC', 'Сталь и форма',
   ['Скрафти железный длинный меч и держи его в инвентаре.'],
   'simplyswords:iron_longsword', [('item', 'simplyswords:iron_longsword', 1)], 80, [('minecraft:iron_ingot', 1)], ['INTRO']),
  build_quest('215B120202ED3838', 'Катана',
   ['Скрафти железную катану и держи её в инвентаре.'],
   'simplyswords:iron_katana', [('item', 'simplyswords:iron_katana', 1)], 100, [('minecraft:iron_ingot', 1)], ['6EB54AE3F7E4CCBC']),
  build_quest('698DC9E2626EC880', 'Коса',
   ['Скрафти железную косу и держи её в инвентаре.'],
   'simplyswords:iron_scythe', [('item', 'simplyswords:iron_scythe', 1)], 110, [('minecraft:iron_ingot', 1)], ['215B120202ED3838']),
  build_quest('434D8F3EDBE036D5', 'Глефа',
   ['Скрафти железную глефу и держи её в инвентаре.'],
   'simplyswords:iron_glaive', [('item', 'simplyswords:iron_glaive', 1)], 110, [('minecraft:iron_ingot', 1)], ['INTRO']),
 ])

# ---------- spellbooks ----------
chapter('spellbooks.snbt', 'irons_spellbooks:copper_spell_book',
 'Iron\'s Spellbooks — большая магическая система: школы огня, льда, молний, крови, святости, эндера и другие. Начни с медной книги заклинаний (Flimsy Journal): скрафти её, добудь чернила и свитки, изучи первые чары. Магия дополняет бой, но требует маны и свитков. Отметь выполнение галочкой. Глава необязательная — её можно начать в любой момент.',
 [('irons_spellbooks:common_ink', 2)],
 [
  build_quest('109603ABC70E3C0E', 'Первая книга заклинаний',
   ['Создай медную книгу заклинаний — с неё начинается путь мага.', 'Магия дополняет бой, но требует маны и свитков. Держи книгу в инвентаре.'],
   'irons_spellbooks:copper_spell_book', [('item', 'irons_spellbooks:copper_spell_book', 1)], 80, [('irons_spellbooks:common_ink', 2)], ['INTRO']),
  build_quest('6AF2DB135426A171', 'Чернила и свитки',
   ['Чернила нужны для начертания свитков.', 'Собери 2 общих чернил и 4 эссенции тайных знаний (arcane essence). Держи их в инвентаре.'],
   'irons_spellbooks:common_ink', [('item', 'irons_spellbooks:common_ink', 2), ('item', 'irons_spellbooks:arcane_essence', 4)], 100, [('irons_spellbooks:uncommon_ink', 1)], ['INTRO']),
  build_quest('2AA120038D7A5538', 'Первые чары',
   ['Добудь свиток заклинания (выпадает в сундуках и с мобов, продаётся у магов, создаётся в кузнице свитков) и держи его в инвентаре.'],
   'irons_spellbooks:scroll', [('item', 'irons_spellbooks:scroll', 1)], 110, [('irons_spellbooks:arcane_essence', 2)], ['109603ABC70E3C0E']),
  build_quest('0BA082115EF1D0FC', 'Мастер школы',
   ['Тайный слиток (Arcane Ingot) — материал для продвинутых магических вещей.', 'Добудь 1 тайный слиток и держи его в инвентаре.'],
   'irons_spellbooks:arcane_ingot', [('item', 'irons_spellbooks:arcane_ingot', 1)], 140, [('irons_spellbooks:rare_ink', 1)], ['2AA120038D7A5538']),
 ])

# ---------- build ----------
total = 0
for fn, icon, intro_desc, intro_rewards, quests in CHAPTERS:
    p = os.path.join(QDIR, fn)
    cur = io.open(p, encoding='utf-8').read()
    cur_title = re.search(r'^\ttitle: "([^"]+)"', cur, re.M).group(1)
    cur_order = int(re.search(r'^\torder_index: (\d+)', cur, re.M).group(1))
    cur_id = re.search(r'^\tid: "([0-9A-F]{16})"', cur, re.M).group(1)
    intro_key = 'modintro:' + fn
    intro_id = hid(intro_key)
    intro_q = build_quest(intro_id, 'С чего начать', [intro_desc], icon,
                          [('check',)], 50, intro_rewards, [], x=-2.0, y=0.0)
    all_q = [intro_q]
    for i, q in enumerate(quests):
        q['deps'] = [intro_id if d == 'INTRO' else d for d in q['deps']]
        q['x'] = float(i * 2); q['y'] = 0.0
        all_q.append(q)
    write_chapter(fn, cur_title, icon, cur_order, cur_id, all_q)
    total += len(all_q)
    print(fn, 'chapter_id', cur_id, 'title', cur_title, 'order', cur_order, 'quests', len(all_q))
print('TOTAL mod chapters:', len(CHAPTERS), 'quests:', total)
