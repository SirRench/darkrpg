# -*- coding: utf-8 -*-
"""Offline validator for DarkRPG datapack/configs.
Catches most static bugs before launching Minecraft:
 - mcfunction syntax: refs, bracket/quote balance, tellraw/title JSON, easy_npc preset paths
 - Easy NPC presets: SNBT syntax, dialog label/button references, unsafe commands, skins
 - trading Offers NBT: item/enchantment/potion ids, bracket balance
 - recipes/advancements JSON, quests SNBT balance, TOML configs, waystones values
Read-only: prints issues and exits 1 if any ERROR.
"""
import os, sys, re, json, zipfile, tomllib, glob

ROOT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
DP_ROOT = os.path.join(ROOT, 'config', 'paxi', 'datapacks')
DP = os.path.join(DP_ROOT, 'darkrpg-core')
FN = os.path.join(DP, 'data', 'darkrpg', 'functions')
PRESET_DIR = os.path.join(DP, 'data', 'darkrpg', 'easy_npc', 'preset')
MODS = os.path.join(ROOT, 'mods')
errors, warns = [], []
def err(msg): errors.append(msg)
def warn(msg): warns.append(msg)

# ---------------- registries from jars (mods + vanilla 1.16.5 assets) ----------------
items, entities, enchants, potions = set(), set(), set(), set()
def scan_lang(namespace, data):
    try: d = json.loads(data.decode('utf-8'))
    except Exception: return
    for k, v in d.items():
        if k.startswith('item.'):
            parts = k.split('.')
            if len(parts) >= 3: items.add(parts[1] + ':' + '.'.join(parts[2:]))
        elif k.startswith('entity.'):
            parts = k.split('.')
            if len(parts) >= 3: entities.add(parts[1] + ':' + parts[2])
        elif k.startswith('enchantment.'):
            parts = k.split('.')
            if len(parts) >= 3: enchants.add(parts[2])
        elif k.startswith('item.minecraft.potion.effect.'):
            potions.add(k[len('item.minecraft.potion.effect.'):])
for f in os.listdir(MODS):
    if not f.endswith('.jar'): continue
    try: z = zipfile.ZipFile(os.path.join(MODS, f))
    except Exception: continue
    for n in z.namelist():
        if n.endswith('lang/en_us.json') and n.startswith('assets/'):
            scan_lang(n.split('/')[1], z.read(n))
        elif n.startswith('assets/') and '/models/item/' in n and n.endswith('.json'):
            ns = n.split('/')[1]; nm = n.split('/')[-1][:-5]
            items.add(ns + ':' + nm)
# vanilla 1.16.5 assets (basic ids)
vjar = os.path.join(os.environ['APPDATA'], '.minecraft', 'libraries', 'net', 'minecraft', 'client', '1.16.5-20210115.111550', 'client-1.16.5-20210115.111550-extra.jar')
if os.path.exists(vjar):
    z = zipfile.ZipFile(vjar)
    for n in z.namelist():
        if n.startswith('assets/minecraft/models/item/') and n.endswith('.json'):
            items.add('minecraft:' + n.split('/')[-1][:-5])
        elif n == 'assets/minecraft/lang/en_us.json':
            scan_lang('minecraft', z.read(n))
for it in ['minecraft:netherite_helmet','minecraft:netherite_chestplate','minecraft:netherite_leggings','minecraft:netherite_boots','minecraft:netherite_ingot','minecraft:netherite_sword','minecraft:horse_spawn_egg','minecraft:iron_horse_armor','minecraft:milk_bucket','minecraft:honey_bottle','minecraft:golden_apple','minecraft:enchanted_book','minecraft:potion','minecraft:written_book','minecraft:barrier','minecraft:bedrock','minecraft:saddle','minecraft:iron_helmet','minecraft:iron_chestplate','minecraft:iron_leggings','minecraft:iron_boots','minecraft:diamond_helmet','minecraft:diamond_chestplate','minecraft:diamond_leggings','minecraft:diamond_boots','minecraft:diamond','minecraft:iron_ingot','minecraft:experience_bottle','minecraft:wind_charge','minecraft:decorated_pot','minecraft:deepslate','minecraft:cobbled_deepslate','minecraft:tuff','minecraft:calcite','minecraft:amethyst_shard','minecraft:netherite_upgrade_smithing_template','minecraft:netherite_upgrade_smithing_template']:
    items.add(it)
for p in ['healing','regeneration','swiftness','strength','fire_resistance','poison','weakness','leaping','night_vision','invisibility','slow_falling','water_breathing','turtle_master','slow','harming','luck']:
    potions.add(p)
for e in ['protection','fire_protection','feather_falling','blast_protection','projectile_protection','respiration','aqua_affinity','thorns','depth_strider','frost_walker','binding_curse','soul_speed','swift_sneak','sharpness','smite','bane_of_arthropods','knockback','fire_aspect','looting','sweeping','efficiency','silk_touch','unbreaking','fortune','power','punch','flame','infinity','luck_of_the_sea','lure','loyalty','impaling','riptide','channeling','multishot','quick_charge','piercing','mending','vanishing_curse']:
    enchants.add(e)

# ---------------- minimal SNBT parser ----------------
class SnbtError(Exception): pass
class Snbt:
    def __init__(self, text): self.s = text; self.i = 0
    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in ' \t\r\n': self.i += 1
    def peek(self): self.ws(); return self.s[self.i] if self.i < len(self.s) else ''
    def expect(self, ch):
        self.ws()
        if self.i >= len(self.s) or self.s[self.i] != ch: raise SnbtError('expected %r at %d' % (ch, self.i))
        self.i += 1
    def parse(self):
        v = self.value()
        self.ws()
        if self.i != len(self.s): raise SnbtError('trailing data at %d' % self.i)
        return v
    def value(self):
        c = self.peek()
        if c == '{': return self.compound()
        if c == '[': return self.list()
        if c in ('"', "'"): return self.string()
        return self.literal()
    def compound(self):
        self.expect('{'); d = {}
        while True:
            self.ws()
            if self.peek() == '}': self.i += 1; return d
            if self.peek() in ('"', "'"): k = self.string()
            else:
                m = re.match(r'[A-Za-z0-9_.+\-]+', self.s[self.i:])
                if not m: raise SnbtError('bad key at %d' % self.i)
                k = m.group(0); self.i += len(k)
            self.expect(':')
            d[k] = self.value()
            self.ws()
            if self.peek() == ',': self.i += 1
            elif self.peek() == '}': self.i += 1; return d
            else: raise SnbtError('expected , or } at %d' % self.i)
    def list(self):
        self.expect('['); self.ws()
        if self.i + 2 < len(self.s) and self.s[self.i] in 'BIL' and self.s[self.i+1] == ';':
            self.i += 2; arr = []
            while True:
                self.ws()
                if self.peek() == ']': self.i += 1; return arr
                arr.append(self.literal())
                self.ws()
                if self.peek() == ',': self.i += 1
                elif self.peek() == ']': self.i += 1; return arr
                else: raise SnbtError('bad array at %d' % self.i)
        arr = []
        while True:
            self.ws()
            if self.peek() == ']': self.i += 1; return arr
            arr.append(self.value())
            self.ws()
            if self.peek() == ',': self.i += 1
            elif self.peek() == ']': self.i += 1; return arr
            else: raise SnbtError('expected , or ] at %d' % self.i)
    def string(self):
        q = self.s[self.i]; self.i += 1; out = []
        while self.i < len(self.s):
            c = self.s[self.i]; self.i += 1
            if c == '\\':
                if self.i >= len(self.s): raise SnbtError('bad escape')
                e = self.s[self.i]; self.i += 1
                if e not in ('\\', '"', "'"):
                    raise SnbtError('invalid escape \\%s at %d' % (e, self.i - 1))
                out.append(e)
            elif c == q: return ''.join(out)
            else: out.append(c)
        raise SnbtError('unterminated string')
    def literal(self):
        self.ws()
        m = re.match(r'[A-Za-z0-9_.+\-]+', self.s[self.i:])
        if not m: raise SnbtError('bad literal at %d' % self.i)
        tok = m.group(0); self.i += len(tok)
        if tok == 'true': return True
        if tok == 'false': return False
        if re.fullmatch(r'[-+]?\d+[bBsSlL]?', tok): return int(tok[:-1] if tok[-1] in 'bBsSlL' else tok)
        if re.fullmatch(r'[-+]?(\d+\.\d*|\.\d+|\d+)([eE][-+]?\d+)?[fFdD]?', tok):
            return float(tok[:-1] if tok[-1] in 'fFdD' else tok)
        return tok

def parse_snbt(text):
    return Snbt(text).parse()

# ---------------- 1. functions ----------------
def strip_ws_cmds(line):
    return line

allfn = set(); fn_lines = {}
for d, _, fs in os.walk(FN):
    for x in fs:
        if x.endswith('.mcfunction'):
            rel = os.path.relpath(os.path.join(d, x), FN).replace('\\', '/')[:-11]
            allfn.add(rel)
            fn_lines[rel] = open(os.path.join(d, x), encoding='utf-8').read().splitlines()

for name, lines in fn_lines.items():
    for i, l in enumerate(lines, 1):
        for m in re.finditer(r'\bfunction (darkrpg:[a-z0-9_/]+)', l):
            if m.group(1)[8:] not in allfn: err('fn %s:%d missing function %s' % (name, i, m.group(1)))
        # brackets outside strings
        ins = None; esc = False; depth = 0
        for ch in l:
            if ins:
                if esc: esc = False
                elif ch == '\\': esc = True
                elif ch == ins: ins = None
            else:
                if ch in ('"', "'") and 'written_book' not in l: ins = ch
                elif ch in '{[': depth += 1
                elif ch in '}]': depth -= 1
        if ins is not None and 'written_book' not in l: warn('fn %s:%d unbalanced string quote' % (name, i))
        if depth != 0 and 'written_book' not in l: err('fn %s:%d unbalanced brackets' % (name, i))
        # tellraw/title JSON anywhere
        m = re.search(r'\btellraw \S+ (\{.*\}|\[.*\])$', l)
        if m:
            try: json.loads(m.group(1))
            except Exception as e: err('fn %s:%d bad tellraw json: %s' % (name, i, str(e)[:50]))
        m = re.search(r'\btitle \S+ (title|subtitle|actionbar) (\{.*\}|".*")$', l)
        if m:
            try: json.loads(m.group(2))
            except Exception as e: err('fn %s:%d bad title json: %s' % (name, i, str(e)[:50]))
        # easy_npc preset ids: must exist as data file and satisfy Easy NPC path/format rules
        for m in re.finditer(r'easy_npc preset (?:import_new|import) data ([a-z0-9_.\-]+:[a-z0-9_./\-]+)', l):
            rl = m.group(1); ns, path = rl.split(':', 1)
            okpath = path.endswith('.npc.snbt') and (path.startswith('easy_npc/preset/') or (ns == 'easy_npc' and path.startswith('preset/')))
            found = False
            for base in [DP, os.path.join(DP_ROOT, 'fortified_towns')]:
                if os.path.exists(os.path.join(base, 'data', ns, *path.split('/'))): found = True
            if not okpath: err('fn %s:%d easy_npc preset id has bad format (need <ns>:easy_npc/preset/<name>.npc.snbt): %s' % (name, i, rl))
            elif not found: err('fn %s:%d easy_npc preset file not found: %s' % (name, i, rl))
        # item / entity ids in simple commands
        for m in re.finditer(r'(?<!effect )\b(?:give|clear) @[a-z](\[[^\]]*\])? ([a-z0-9_.\-]+:[a-z0-9_./\-]+)', l):
            if m.group(2) not in items: warn('fn %s:%d unknown item id %s' % (name, i, m.group(2)))
        for m in re.finditer(r'\bsummon ([a-z0-9_.\-]+:[a-z0-9_./\-]+)', l):
            if m.group(1) not in entities and ':' in m.group(1): warn('fn %s:%d unknown entity id %s' % (name, i, m.group(1)))

# ---------------- 2. Easy NPC presets ----------------
unsafe_cmds = set('ban,ban-ip,banlist,debug,deop,difficulty,forceload,function,gamerule,kick,op,pardon,reload,save-all,save-off,save-on,schedule,setidletimeout,setworldspawn,spawnpoint,spreadplayers,stop,whitelist'.split(','))
secp = os.path.join(ROOT, 'config', 'easy_npc', 'security.cfg')
if os.path.exists(secp):
    for l in open(secp, encoding='utf-8', errors='replace'):
        if l.startswith('unsafeNpcCommands='): unsafe_cmds = set(l.split('=', 1)[1].strip().split(','))
preset_files = sorted([f for f in os.listdir(PRESET_DIR) if f.endswith('.npc.snbt')])
if not preset_files: err('no Easy NPC presets found')
for f in preset_files:
    try: d = parse_snbt(open(os.path.join(PRESET_DIR, f), encoding='utf-8').read())
    except Exception as e: err('preset %s SNBT parse error: %s' % (f, e)); continue
    meta = d.get('PresetMetadata', {}); data = d.get('data', {})
    if not meta: err('preset %s: no PresetMetadata' % f); continue
    if meta.get('access') not in ('PUBLIC', 'RESTRICTED', None): err('preset %s: bad access %r' % (f, meta.get('access')))
    if meta.get('entityTypeId') != data.get('id'): err('preset %s: entityTypeId != data.id' % f)
    if data.get('id') not in entities: warn('preset %s: unknown entity type %s' % (f, data.get('id')))
    if meta.get('variantType') != data.get('VariantType'): err('preset %s: variant mismatch' % f)
    try: json.loads(data.get('CustomName', '{}'))
    except Exception: err('preset %s: CustomName not valid JSON' % f)
    dialogs = data.get('DialogData', {}).get('DialogDataSet', [])
    if not dialogs: err('preset %s: no dialogs' % f)
    labels = [dg.get('Label') for dg in dialogs]
    if len(labels) != len(set(labels)): err('preset %s: duplicate dialog labels %s' % (f, labels))
    if 'default' not in labels and not any(dg.get('Priority') for dg in dialogs): warn('preset %s: no default dialog' % f)
    for dg in dialogs:
        lbl = dg.get('Label'); blabels = []
        texts = dg.get('Texts', [])
        if not texts or not texts[0].get('Text'): err('preset %s dialog %s: empty text' % (f, lbl))
        for b in dg.get('Buttons', []):
            blabels.append(b.get('Label'))
            if not b.get('Name'): err('preset %s dialog %s: button without Name' % (f, lbl))
            for a in b.get('Actions', []):
                t = a.get('Type')
                if t == 'OPEN_NAMED_DIALOG' and a.get('Cmd') not in labels:
                    err('preset %s dialog %s button %s: opens missing dialog %r' % (f, lbl, b.get('Label'), a.get('Cmd')))
                if t == 'COMMAND':
                    cmd = a.get('Cmd', '').strip()
                    if cmd.startswith('/'): cmd = cmd[1:]
                    root = cmd.split()[0] if cmd else ''
                    if root in unsafe_cmds: err('preset %s: blocked command root %s in %s' % (f, root, b.get('Label')))
                    # check give item id
                    mm = re.match(r'give @initiator ([a-z0-9_.\-]+:[a-z0-9_./\-]+)', cmd)
                    if mm and mm.group(1) not in items: warn('preset %s: unknown give item %s' % (f, mm.group(1)))
                    mm = re.match(r'tellraw @initiator (\{.*\}|\[.*\])$', cmd)
                    if mm:
                        try: json.loads(mm.group(1))
                        except Exception: err('preset %s: bad tellraw JSON in command' % f)
        if len(blabels) != len(set(blabels)): err('preset %s dialog %s: duplicate button labels' % (f, lbl))
        for b in dg.get('Buttons', []):
            for c in b.get('Conditions', []):
                if c.get('Type') == 'SCOREBOARD' and c.get('Name') not in ('darkrpg.rep_north', 'darkrpg.rep_east', 'darkrpg.rep_west', 'darkrpg.guild_rank'):
                    warn('preset %s: scoreboard condition on %s' % (f, c.get('Name')))
# registry of presets referenced by functions vs files
ref_presets = set()
for name, lines in fn_lines.items():
    for l in lines:
        for m in re.finditer(r'easy_npc preset import_new data darkrpg:easy_npc/preset/([a-z0-9_]+)\.npc\.snbt', l):
            ref_presets.add(m.group(1))
for f in preset_files:
    nm = f[:-len('.npc.snbt')]
    if nm not in ref_presets: warn('preset %s not referenced by any function' % nm)
for nm in ref_presets:
    if nm + '.npc.snbt' not in preset_files: err('function references missing preset %s' % nm)

# ---------------- 3. Offers NBT in services/setup ----------------
setup = '\n'.join(fn_lines.get('services/setup', []))
for i, l in enumerate(fn_lines.get('services/setup', []), 1):
    if not l.startswith('summon minecraft:villager'): continue
    m = re.search(r'(\{VillagerData:.*\})$', l)
    if not m: err('services/setup:%d cannot isolate NBT' % i); continue
    try: d = parse_snbt(m.group(1))
    except Exception as e: err('services/setup:%d NBT parse error: %s' % (i, e)); continue
    rec = d.get('Offers', {}).get('Recipes', [])
    if not rec: err('services/setup:%d no Offers.Recipes' % i)
    for j, t in enumerate(rec):
        for k in ('buy', 'buyB', 'sell'):
            if k in t:
                it = t[k].get('id')
                if it not in items: warn('services/setup:%d trade %d: unknown item %s' % (i, j, it))
                if not isinstance(t[k].get('Count'), int): err('services/setup:%d trade %d: bad Count' % (i, j))
        if 'buy' not in t or 'sell' not in t: err('services/setup:%d trade %d: missing buy/sell' % (i, j))
        for k in ('maxUses', 'uses', 'xp', 'specialPrice', 'demand'):
            if k not in t: err('services/setup:%d trade %d: missing %s' % (i, j, k))
        sell = t.get('sell', {}); tag = sell.get('tag', {})
        if 'display' in tag:
            nm = tag['display'].get('Name')
            try: json.loads(nm)
            except Exception: err('services/setup:%d trade %d: bad display Name JSON' % (i, j))
        for en in tag.get('Enchantments', []) + tag.get('StoredEnchantments', []):
            eid = en.get('id', '').replace('minecraft:', '')
            if eid not in enchants: warn('services/setup:%d trade %d: unknown enchant %s' % (i, j, eid))
        pot = tag.get('Potion')
        if pot:
            pid = pot.replace('minecraft:', '')
            if pid not in potions: warn('services/setup:%d trade %d: unknown potion %s' % (i, j, pid))

# ---------------- 4. recipes / JSON files in datapacks ----------------
for base in [DP_ROOT]:
    for d, _, fs in os.walk(base):
        for x in fs:
            if x.endswith('.json'):
                p = os.path.join(d, x)
                try: d2 = json.load(open(p, encoding='utf-8'))
                except Exception as e: err('bad JSON %s: %s' % (os.path.relpath(p, base), str(e)[:60])); continue
                if '/recipes/' in p.replace('\\', '/'):
                    for key in ('item',):
                        pass
                    rtype = d2.get('type')
                    if rtype == 'minecraft:smithing':
                        err('recipe %s: invalid recipe type minecraft:smithing (1.20.1 uses smithing_transform)' % os.path.basename(p))
                    res = d2.get('result')
                    if isinstance(res, dict) and 'item' in res and res['item'] not in items:
                        warn('recipe %s: unknown result item %s' % (os.path.basename(p), res['item']))
                    if isinstance(res, str) and res not in items:
                        warn('recipe %s: unknown result item %s' % (os.path.basename(p), res))
                    def keyscan(o):
                        if isinstance(o, dict):
                            if 'item' in o and isinstance(o['item'], str) and o['item'] not in items and not o['item'].endswith('_spawn_egg'):
                                warn('recipe %s: unknown ingredient %s' % (os.path.basename(p), o['item']))
                            for v in o.values(): keyscan(v)
                        elif isinstance(o, list):
                            for v in o: keyscan(v)
                    keyscan(d2)

# ---------------- 5. quests ----------------
qdir = os.path.join(ROOT, 'config', 'ftbquests', 'quests')
ids = {}
for d, _, fs in os.walk(qdir):
    for x in fs:
        if not x.endswith('.snbt'): continue
        p = os.path.join(d, x); t = open(p, encoding='utf-8').read()
        if t.count('{') != t.count('}') or t.count('[') != t.count(']'): err('quest %s: unbalanced brackets' % x)
        for m in re.finditer(r'\bid: "([0-9A-F]{16})"', t):
            ids.setdefault(m.group(1), []).append(x)
for k, v in ids.items():
    if len(v) > 1: err('duplicate quest id %s in %s' % (k, v))

# quest dependencies / task sanity
allq = set(); deps_all = []
for d, _, fs in os.walk(qdir):
    for x in fs:
        if not x.endswith('.snbt') or x in ('data.snbt', 'chapter_groups.snbt'): continue
        t = open(os.path.join(d, x), encoding='utf-8').read()
        allq.update(re.findall(r'\bid: "([0-9A-F]{16})"', t))
        for m in re.finditer(r'dependencies: \[([^\]]*)\]', t):
            for dep in re.findall(r'"([0-9A-F]{16})"', m.group(1)):
                deps_all.append((x, dep))
        if '"checkmark"' in t: err('quest file %s has checkmark task' % x)
        for m in re.finditer(r'auto: "([a-z_]+)"', t):
            if m.group(1) not in ('default','disabled','enabled','no_toast','invisible'):
                err('quest file %s: bad reward auto %s' % (x, m.group(1)))
for x, dep in deps_all:
    if dep not in allq: err('quest file %s depends on unknown quest %s' % (x, dep))

# ---------------- 6. configs ----------------
way = os.path.join(ROOT, 'config', 'waystones-common.toml')
try:
    w = tomllib.load(open(way, 'rb'))
    xp = w.get('xpCost', {})
    if float(xp.get('minimumBaseXpCost', 0)) != 0.0 or float(xp.get('waystoneXpCostMultiplier', 0)) != 0.0:
        err('waystones xp cost is not free: min=%s mult=%s' % (xp.get('minimumBaseXpCost'), xp.get('waystoneXpCostMultiplier')))
except Exception as e: err('waystones-common.toml parse error: %s' % e)

# ---------------- report ----------------
print('functions:', len(allfn), '| presets:', len(preset_files), '| items known:', len(items), '| enchants:', len(enchants))
for wmsg in warns[:40]: print('WARN:', wmsg)
if len(warns) > 40: print('... %d more warns' % (len(warns) - 40))
for e in errors[:60]: print('ERROR:', e)
if len(errors) > 60: print('... %d more errors' % (len(errors) - 60))
print('RESULT:', 'OK' if not errors else 'FAILED (%d errors, %d warnings)' % (len(errors), len(warns)))
sys.exit(1 if errors else 0)
