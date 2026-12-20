# -*- coding: utf-8 -*-
"""Deep command/SNBT/selector validator for DarkRPG functions and presets."""
import os, sys, re, json, io, runpy, contextlib, zipfile, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
DP = os.path.join(ROOT, 'config', 'paxi', 'datapacks', 'darkrpg-core')
FN = os.path.join(DP, 'data', 'darkrpg', 'functions')
PRESET = os.path.join(DP, 'data', 'darkrpg', 'easy_npc', 'preset')
MODS = os.path.join(ROOT, 'mods')

# ---- registries via validate_pack globals (suppress its output) ----
buf = io.StringIO()
g = {}
_src = open(r'C:\Users\komli\.opencode\plan\validate_pack.py', encoding='utf-8').read().replace('sys.exit(1 if errors else 0)', '')
with contextlib.redirect_stdout(buf):
    exec(compile(_src, 'validate_pack.py', 'exec'), g)
ITEMS = set(g['items']); ENTITIES = set(g['entities']); ENCHANTS = set(g['enchants']); POTIONS = set(g['potions'])
BLOCKS = set(); EFFECTS = set()
for f in os.listdir(MODS):
    if not f.endswith('.jar'): continue
    try: z = zipfile.ZipFile(os.path.join(MODS, f))
    except Exception: continue
    for n in z.namelist():
        m = re.match(r'assets/([^/]+)/blockstates/([^/]+)\.json$', n)
        if m: BLOCKS.add(m.group(1) + ':' + m.group(2))
        if n.endswith('lang/en_us.json') and n.startswith('assets/'):
            try: d = json.loads(z.read(n).decode('utf-8'))
            except Exception: continue
            for k in d:
                if k.startswith('block.'):
                    p = k.split('.')
                    if len(p) >= 3: BLOCKS.add(p[1] + ':' + '.'.join(p[2:]))
                elif k.startswith('effect.'):
                    p = k.split('.')
                    if len(p) >= 3: EFFECTS.add(p[1] + ':' + '.'.join(p[2:]))
vjar = os.path.join(os.environ['APPDATA'], '.minecraft', 'libraries', 'net', 'minecraft', 'client', '1.16.5-20210115.111550', 'client-1.16.5-20210115.111550-extra.jar')
if os.path.exists(vjar):
    z = zipfile.ZipFile(vjar)
    for n in z.namelist():
        m = re.match(r'assets/minecraft/blockstates/([^/]+)\.json$', n)
        if m: BLOCKS.add('minecraft:' + m.group(1))
for b in 'deepslate cobbled_deepslate tuff calcite amethyst_block budding_amethyst amethyst_cluster large_amethyst_bud medium_amethyst_bud small_amethyst_bud smooth_basalt dripstone_block pointed_dripstone moss_block azalea flowering_azalea spore_blossom cave_vines cave_vines_plant glow_lichen sculk sculk_vein sculk_catalyst sculk_shrieker sculk_sensor mud packed_mud mangrove_log mangrove_planks mangrove_roots muddy_mangrove_roots rooted_dirt hanging_roots moss_carpet reinforced_deepslate chiseled_deepslate polished_deepslate deepslate_bricks deepslate_tiles cracked_deepslate_bricks cracked_deepslate_tiles dark_oak_planks oak_planks sprue_planks?'.split():
    BLOCKS.add('minecraft:' + b.rstrip('?'))
BLOCKS.add('#minecraft:leaves'); BLOCKS.add('#darkrpg:tree')
for e in 'night_vision invisibility jump_boost fire_resistance swiftness slowness water_breathing instant_health instant_damage poison regeneration resistance weakness luck unluck strength absorption saturation glowing levitation mining_fatigue health_boost hunger harm heal darkness wither'.split():
    EFFECTS.add(e)
VANILLA_DIMS = {'minecraft:overworld','minecraft:the_nether','minecraft:the_end'}
VANILLA_GAMEMODES = {'survival','creative','adventure','spectator'}
SORTS = {'arbitrary','nearest','furthest','random'}
OPS = {'=','+=','-=','*=','/=','%=','><','<','>','><='}
NUM = re.compile(r'^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?[bBsSlLfFdD]?$')
COORD = re.compile(r'^(\^[+-]?(\d+\.?\d*|\.\d+)?|~[+-]?(\d+\.?\d*|\.\d+)?|[+-]?(\d+\.?\d*|\.\d+))$')
INT = re.compile(r'^[+-]?\d+$')
RANGE = re.compile(r'^(?:[+-]?\d+(?:\.\d+)?)?(?:\.\.[+-]?\d+(?:\.\d+)?|\.\.)?$|^[+-]?\d+(?:\.\d+)?$')

# ---- SNBT parser ----
class SnbtError(Exception): pass
def parse_snbt(s, i=0):
    n = len(s)
    def ws(j):
        while j < n and s[j] in ' \t\r\n': j += 1
        return j
    i = ws(i)
    if i >= n: raise SnbtError('eof')
    c = s[i]
    if c == '{':
        out = {}; i = ws(i+1)
        if i < n and s[i] == '}': return out, i+1
        while True:
            i = ws(i)
            if i < n and s[i] in ('"', "'"):
                k, i = read_str(s, i)
            else:
                m = re.match(r'[A-Za-z0-9_.\-+]+', s[i:])
                if not m: raise SnbtError('bad key at %d' % i)
                k = m.group(0); i += len(k)
            i = ws(i)
            if i >= n or s[i] != ':': raise SnbtError('expected : at %d' % i)
            v, i = parse_snbt(s, i+1)
            out[k] = v
            i = ws(i)
            if i < n and s[i] == ',': i += 1; continue
            if i < n and s[i] == '}': return out, i+1
            raise SnbtError('expected , or } at %d' % i)
    if c == '[':
        i = ws(i+1)
        if i+1 < n and s[i] in 'BIL' and s[i+1] == ';':
            typ = s[i]; i = ws(i+2); arr = []
            while True:
                m = re.match(r'[+-]?\d+[bBsSlL]?', s[i:])
                if not m: raise SnbtError('bad array elem at %d' % i)
                arr.append(m.group(0)); i += len(m.group(0)); i = ws(i)
                if i < n and s[i] == ',': i = ws(i+1); continue
                if i < n and s[i] == ']': return ('ARR', typ, arr), i+1
                raise SnbtError('bad array at %d' % i)
        if i < n and s[i] == ']': return [], i+1
        lst = []
        while True:
            v, i = parse_snbt(s, i)
            lst.append(v); i = ws(i)
            if i < n and s[i] == ',': i += 1; continue
            if i < n and s[i] == ']': return lst, i+1
            raise SnbtError('expected , or ] at %d' % i)
    if c in ('"', "'"):
        return read_str(s, i)
    m = re.match(r'[A-Za-z0-9_.\-+]+', s[i:])
    if not m: raise SnbtError('unexpected char %r at %d' % (c, i))
    tok = m.group(0); i += len(tok)
    if tok == 'true': return True, i
    if tok == 'false': return False, i
    if NUM.match(tok):
        return tok, i
    return tok, i

def read_str(s, i):
    q = s[i]; i += 1; out = []
    while i < len(s):
        c = s[i]
        if c == '\\':
            if i+1 >= len(s): raise SnbtError('dangling escape')
            out.append(s[i+1]); i += 2; continue
        if c == q: return ''.join(out), i+1
        out.append(c); i += 1
    raise SnbtError('unterminated string')

def snbt_full(s):
    v, i = parse_snbt(s, 0)
    if s[i:].strip(): raise SnbtError('trailing %r' % s[i:i+15])
    return v

# ---- tokenizer ----
def split_top(s):
    out = []; cur = []; depth = 0; q = None; esc = False
    for ch in s:
        if q:
            cur.append(ch)
            if esc: esc = False
            elif ch == '\\': esc = True
            elif ch == q: q = None
        else:
            if ch in ('"', "'"): q = ch; cur.append(ch)
            elif ch in '{[': depth += 1; cur.append(ch)
            elif ch in '}]': depth -= 1; cur.append(ch)
            elif ch.isspace() and depth == 0:
                if cur: out.append(''.join(cur)); cur = []
            else: cur.append(ch)
    if cur: out.append(''.join(cur))
    return out

errors = []; warns = []
def err(f, ln, msg, line=''):
    errors.append('%s:%d %s | %s' % (f, ln, msg, line[:150]))
def warn(f, ln, msg, line=''):
    warns.append('%s:%d %s | %s' % (f, ln, msg, line[:130]))

fns = {}
for d, _, fs in os.walk(FN):
    for x in fs:
        if x.endswith('.mcfunction'):
            rel = os.path.relpath(os.path.join(d, x), FN).replace('\\', '/')[:-11]
            fns[rel] = open(os.path.join(d, x), encoding='utf-8').read().splitlines()
OBJS = set()
for name, lines in fns.items():
    for l in lines:
        m = re.match(r'\s*scoreboard objectives add (\S+)', l)
        if m: OBJS.add(m.group(1))
DIMENSIONS = set(VANILLA_DIMS)
for base in [os.path.join(ROOT, 'config', 'paxi', 'datapacks')]:
    for d, _, fs in os.walk(base):
        for f in fs:
            if f.endswith('.json'):
                try: j = json.load(open(os.path.join(d, f), encoding='utf-8'))
                except Exception: continue
                if isinstance(j, dict) and j.get('type') == 'minecraft:dimension' and 'dimension' in d.replace('\\', '/'):
                    DIMENSIONS.add('darkrpg:' + f[:-5])
PREDICATES = set()
for ns_dir in os.listdir(os.path.join(ROOT, 'config', 'paxi', 'datapacks')):
    p = os.path.join(ROOT, 'config', 'paxi', 'datapacks', ns_dir, 'data')
    if not os.path.isdir(p): continue
    for ns in os.listdir(p):
        pd = os.path.join(p, ns, 'predicates')
        if os.path.isdir(pd):
            for d, _, fs in os.walk(pd):
                for f in fs:
                    if f.endswith('.json'):
                        PREDICATES.add(ns + ':' + os.path.relpath(os.path.join(d, f), pd).replace('\\', '/')[:-5])

# ---- validators ----
def is_sel(t): return t.startswith('@')
def check_sel(t, f, ln, line, ctx=''):
    if not t.startswith('@'): return
    if len(t) < 2 or t[1] not in 'aeprs':
        err(f, ln, 'bad selector %s' % t, line); return
    if len(t) == 2: return
    if t[2] != '[' or not t.endswith(']'):
        err(f, ln, 'bad selector brackets %s' % t, line); return
    inner = t[3:-1]
    if not inner.strip(): return
    # split top-level commas
    parts = []; cur = []; depth = 0; q = None; esc = False
    for ch in inner:
        if q:
            cur.append(ch)
            if esc: esc = False
            elif ch == '\\': esc = True
            elif ch == q: q = None
        else:
            if ch in ('"', "'"): q = ch; cur.append(ch)
            elif ch in '{[': depth += 1; cur.append(ch)
            elif ch in '}]': depth -= 1; cur.append(ch)
            elif ch == ',' and depth == 0: parts.append(''.join(cur).strip()); cur = []
            else: cur.append(ch)
    if cur: parts.append(''.join(cur).strip())
    keys = set()
    for part in parts:
        if '=' not in part:
            err(f, ln, 'selector arg without = : %s' % part, line); continue
        k, v = part.split('=', 1); keys.add(k)
        if k in ('x','y','z','dx','dy','dz'):
            if not re.match(r'^[+-]?(\d+\.?\d*|\.\d+)$', v): err(f, ln, 'bad selector coord %s=%s' % (k, v), line)
        elif k == 'distance':
            if not RANGE.match(v): err(f, ln, 'bad distance range %s' % v, line)
        elif k in ('x_rotation','y_rotation'):
            if not RANGE.match(v): err(f, ln, 'bad rotation range %s' % v, line)
        elif k == 'limit':
            if not INT.match(v) or int(v) <= 0: err(f, ln, 'bad limit %s' % v, line)
        elif k == 'sort':
            if v not in SORTS: err(f, ln, 'bad sort %s' % v, line)
        elif k == 'gamemode':
            vv = v[1:] if v.startswith('!') else v
            if vv not in VANILLA_GAMEMODES: err(f, ln, 'bad gamemode %s' % v, line)
        elif k == 'level':
            if not RANGE.match(v): err(f, ln, 'bad level range %s' % v, line)
        elif k == 'tag':
            if not re.match(r'^!?[A-Za-z0-9_.\-+]+$', v): err(f, ln, 'bad tag %s' % v, line)
        elif k == 'name':
            if not (v.startswith('"') or v.startswith("'") or re.match(r'^[A-Za-z0-9_.\-]+$', v)) and not v.startswith('!'): pass
        elif k == 'team':
            pass
        elif k == 'type':
            for tt in v.split(','):
                tt = tt.lstrip('!')
                if tt.startswith('#'): continue
                if tt not in ENTITIES and not tt.endswith(']*'):
                    # only warn for unknown ids to catch typos in our own selectors
                    if not any(tt == x for x in ENTITIES): warn(f, ln, 'selector type not in lang registry: %s %s' % (tt, ctx), line)
        elif k == 'nbt':
            try: snbt_full(v)
            except SnbtError as e: err(f, ln, 'bad selector nbt: %s' % e, line)
        elif k == 'scores':
            if not (v.startswith('{') and v.endswith('}')): err(f, ln, 'bad scores %s' % v, line); continue
            s = v[1:-1]
            for ent in [x.strip() for x in s.split(',') if x.strip()]:
                if '=' not in ent: err(f, ln, 'bad scores entry %s' % ent, line); continue
                ok, ov = ent.split('=', 1)
                if not re.match(r'^[A-Za-z0-9_.\-]+$', ok): err(f, ln, 'bad scores objective %s' % ok, line)
                elif ok not in OBJS: err(f, ln, 'selector scores unknown objective %s' % ok, line)
                if not RANGE.match(ov): err(f, ln, 'bad scores range %s=%s' % (ok, ov), line)
        elif k == 'predicate':
            for pp in v.split(','):
                if ':' in pp and pp.split(':',1)[0] in ('darkrpg',) and pp not in PREDICATES:
                    err(f, ln, 'selector unknown predicate %s' % pp, line)
        elif k == 'advancements':
            pass
        else:
            err(f, ln, 'unknown selector arg %s' % k, line)
    for d_, b_ in (('dx','x'),('dy','y'),('dz','z')):
        if d_ in keys and b_ not in keys:
            err(f, ln, 'selector has %s without %s' % (d_, b_), line)
    if ('dx' in keys or 'dz' in keys) and not ('y' in keys and 'dy' in keys):
        err(f, ln, 'vertical box selector missing y/dy (defaults to source y)', line)

def check_range(v, f, ln, line):
    if not RANGE.match(v): err(f, ln, 'bad range %s' % v, line)

def split_item(item):
    """item[state]{nbt} -> (id, snbt or None)"""
    i = item.find('{'); state = None; nbt = None
    base = item if i < 0 else item[:i]
    if i >= 0:
        nbt = item[i:]
    j = base.find('[')
    if j >= 0: state = base[j:]; base = base[:j]
    return base, state, nbt

def item_id_fix(i):
    return i if ':' in i else 'minecraft:' + i

def check_item(item, f, ln, line, allow_count=False):
    if item.startswith('#'): return
    base, state, nbt = split_item(item)
    if not re.match(r'^[a-z0-9_.\-]+:[a-z0-9_./\-]+$', base):
        err(f, ln, 'bad item id syntax: %s' % item[:60], line); return None
    if base not in ITEMS: warn(f, ln, 'unknown item id %s' % base, line)
    if nbt:
        try: d = snbt_full(nbt)
        except SnbtError as e: err(f, ln, 'item %s bad nbt: %s' % (base, e), line); d = None
        if isinstance(d, dict):
            if 'Enchantments' in d:
                for en in d['Enchantments'] if isinstance(d['Enchantments'], list) else []:
                    if isinstance(en, dict) and 'id' in en:
                        eid = str(en['id'])
                        if eid not in ENCHANTS and eid.split(':')[-1] not in ENCHANTS:
                            err(f, ln, 'unknown enchantment %s' % eid, line)
            if 'Potion' in d:
                pid = str(d['Potion']).replace('minecraft:','').replace('long_','').replace('strong_','')
                if pid not in POTIONS: warn(f, ln, 'unknown potion %s' % d['Potion'], line)
            if 'BlockEntityTag' in d and isinstance(d['BlockEntityTag'], dict) and 'Items' in d['BlockEntityTag']:
                for it in d['BlockEntityTag']['Items']:
                    if isinstance(it, dict) and 'id' in it:
                        check_item(str(it['id']), f, ln, line)
        return d
    return None

def check_block(bp, f, ln, line):
    if bp.startswith('#'):
        if bp not in BLOCKS: warn(f, ln, 'unknown block tag %s' % bp, line)
        return
    base, state, nbt = split_item(bp)
    if not re.match(r'^[a-z0-9_.\-]+:[a-z0-9_./\-]+$', base):
        err(f, ln, 'bad block id syntax %s' % bp[:60], line); return
    if base not in BLOCKS: warn(f, ln, 'unknown block id %s' % base, line)
    if state:
        if not (state.startswith('[') and state.endswith(']')): err(f, ln, 'bad block state %s' % state[:40], line)
        else:
            for kv in state[1:-1].split(','):
                if kv and '=' not in kv: err(f, ln, 'bad block state entry %s' % kv, line)
    if nbt:
        try: snbt_full(nbt)
        except SnbtError as e: err(f, ln, 'block %s bad nbt: %s' % (base, e), line)

def is_coord(t): return bool(COORD.match(t))
def check_coords(toks, f, ln, line, pos=None):
    if len(toks) < 3 or not all(is_coord(x) for x in toks[:3]):
        err(f, ln, 'bad coordinates %s' % ' '.join(toks[:4]), line); return False
    return True

VALID_ENTITY_EXTRA = {'minecraft:marker'}
def check_entity(eid, f, ln, line):
    e = item_id_fix(eid)
    if e not in ENTITIES and e not in VALID_ENTITY_EXTRA:
        # vanilla mobs may be missing from lang-based registry; build known vanilla set lazily
        if e.split(':')[0] == 'minecraft' and e.split(':')[1] in VANILLA_ENTITIES: return
        warn(f, ln, 'unknown entity id %s' % eid, line)
VANILLA_ENTITIES = set('allay area_effect_cloud armor_stand arrow axolotl bat bee blaze block_display boat breeze? camel cat cave_spider chest_boat chest_minecart chicken cod command_block_minecart cow creeper dolphin donkey dragon_fireball drowned egg end_crystal ender_dragon ender_pearl enderman endermite evoker experience_bottle experience_orb eye_of_ender falling_block fireball firework_rocket fishing_bobber fox frog furnace_minecart ghast giant glow_item_frame glow_squid goat guardian hoglin horse husk illusioner interaction iron_golem item item_display item_frame llama lightning_bolt magma_cube marker minecart mooshroom mule ocelot painting panda parrot phantom pig piglin piglin_brute pillager polar_bear potion snowball? pufferfish rabbit ravager real_player? salvaged? sheep shulker shulker_bullet silverfish skeleton skeleton_horse slime small_fireball sniffer snow_golem spawner_minecart spectral_arrow spider squid stray strider tadpole tnt tnt_minecart trader_llama trident tropical_fish turtle vex villager vindicator wandering_trader warden witch wither wither_skeleton wither_skull wolf zoglin zombie zombie_horse zombie_villager zombified_piglin'.split())
VANILLA_ENTITIES = {x.rstrip('?') for x in VANILLA_ENTITIES}
ENTITIES.add('minecraft:marker')

def check_score_holder(tgt, obj, f, ln, line, write=False):
    if tgt.startswith('@'):
        check_sel(tgt, f, ln, line)
    if obj not in OBJS:
        err(f, ln, 'unknown objective %s' % obj, line)

def check_path(p, f, ln, line):
    # basic NBT path validation
    if p == '': return
    depth = 0; q = None; esc = False
    for ch in p:
        if q:
            if esc: esc = False
            elif ch == '\\': esc = True
            elif ch == q: q = None
        else:
            if ch in ('"', "'"): q = ch
            elif ch in '[': depth += 1
            elif ch in ']': depth -= 1
            elif ch == ' ' and depth == 0:
                err(f, ln, 'space in NBT path %s' % p, line); return
    if q is not None or depth != 0: err(f, ln, 'unbalanced NBT path %s' % p, line)

def check_nbt_tag(tag, f, ln, line):
    if not re.match(r'^[a-z0-9_.\-]+:[a-z0-9_./\-]+$', tag):
        err(f, ln, 'bad registry id %s' % tag, line)

def validate_cmd(toks, f, ln, line, in_exec=False):
    if not toks: return
    c = toks[0]; a = toks[1:]
    if c == 'execute':
        i = 1; n = len(toks)
        while i < n:
            t = toks[i]
            if t == 'run':
                validate_cmd(toks[i+1:], f, ln, line, in_exec=True); return
            if t in ('as','at'):
                if i+1 >= n: err(f, ln, 'execute %s missing target' % t, line); return
                if toks[i+1].startswith('@'): check_sel(toks[i+1], f, ln, line)
                i += 2
            elif t == 'positioned':
                if i+1 < n and toks[i+1] == 'as':
                    if i+2 >= n: err(f, ln, 'positioned as missing target', line); return
                    check_sel(toks[i+2], f, ln, line); i += 3
                else:
                    if not check_coords(toks[i+1:i+4], f, ln, line): return
                    i += 4
            elif t == 'rotated':
                if i+1 < n and toks[i+1] == 'as':
                    if i+2 >= n: err(f, ln, 'rotated as missing target', line); return
                    check_sel(toks[i+2], f, ln, line); i += 3
                else:
                    if i+2 >= n or not NUM.match(toks[i+1]) or not NUM.match(toks[i+2]):
                        err(f, ln, 'bad rotated args', line); return
                    i += 3
            elif t == 'facing':
                if i+1 < n and toks[i+1] == 'entity':
                    if i+3 >= n: err(f, ln, 'facing entity missing args', line); return
                    check_sel(toks[i+2], f, ln, line)
                    if toks[i+3] not in ('eyes','feet'): err(f, ln, 'facing entity bad anchor', line)
                    i += 4
                else:
                    if not check_coords(toks[i+1:i+4], f, ln, line): return
                    i += 4
            elif t == 'align':
                if i+1 >= n or not re.match(r'^[xyz]+$', toks[i+1]) or len(set(toks[i+1])) != len(toks[i+1]):
                    err(f, ln, 'bad align', line); return
                i += 2
            elif t == 'anchored':
                if i+1 >= n or toks[i+1] not in ('eyes','feet'): err(f, ln, 'bad anchored', line); return
                i += 2
            elif t == 'in':
                if i+1 >= n or not re.match(r'^[a-z0-9_.\-]+:[a-z0-9_./\-]+$', toks[i+1]): err(f, ln, 'bad dimension', line); return
                if toks[i+1] not in DIMENSIONS and toks[i+1] in VANILLA_DIMS: pass
                i += 2
            elif t == 'on':
                if i+1 >= n or toks[i+1] not in ('attacker','controller','leasher','owner','passengers','target','vehicle'): err(f, ln, 'bad on relation', line); return
                i += 2
            elif t == 'summon':
                if i+1 >= n: err(f, ln, 'execute summon missing entity', line); return
                check_entity(toks[i+1], f, ln, line); i += 2
            elif t in ('if','unless'):
                if i+1 >= n: err(f, ln, 'execute %s missing kind' % t, line); return
                kind = toks[i+1]
                if kind == 'block':
                    if i+4 >= n or not check_coords(toks[i+2:i+5], f, ln, line): return
                    check_block(toks[i+5] if i+5 < n else '', f, ln, line); i += 6
                elif kind == 'blocks':
                    if i+10 >= n or not all(is_coord(x) for x in toks[i+2:i+11]): err(f, ln, 'bad if blocks coords', line); return
                    if toks[i+11] not in ('all','masked') if i+11 < n else True: err(f, ln, 'bad if blocks mode', line); return
                    i += 12
                elif kind == 'biome':
                    if i+4 >= n or not check_coords(toks[i+2:i+5], f, ln, line): return
                    i += 6
                elif kind == 'loaded':
                    if i+4 >= n or not check_coords(toks[i+2:i+5], f, ln, line): return
                    i += 5
                elif kind == 'dimension':
                    if i+2 >= n: err(f, ln, 'if dimension missing id', line); return
                    i += 3
                elif kind == 'entity':
                    if i+2 >= n: err(f, ln, 'if entity missing selector', line); return
                    check_sel(toks[i+2], f, ln, line); i += 3
                elif kind == 'predicate':
                    if i+2 >= n: err(f, ln, 'if predicate missing id', line); return
                    i += 3
                elif kind == 'score':
                    if i+4 >= n: err(f, ln, 'if score missing args', line); return
                    if toks[i+4] == 'matches':
                        if i+5 >= n: err(f, ln, 'if score matches missing range', line); return
                        check_score_holder(toks[i+2], toks[i+3], f, ln, line)
                        check_range(toks[i+5], f, ln, line); i += 6
                    else:
                        if i+6 >= n: err(f, ln, 'if score compare missing args', line); return
                        check_score_holder(toks[i+2], toks[i+3], f, ln, line)
                        if toks[i+4] not in ('<','<=','=','>=','>','><'): err(f, ln, 'bad score compare op %s' % toks[i+4], line)
                        check_score_holder(toks[i+5], toks[i+6], f, ln, line); i += 7
                elif kind == 'data':
                    if i+2 >= n: err(f, ln, 'if data missing sub', line); return
                    sub = toks[i+2]
                    if sub == 'block':
                        if i+6 >= n or not check_coords(toks[i+3:i+6], f, ln, line): return
                        check_path(toks[i+6], f, ln, line); i += 7
                    elif sub == 'entity':
                        if i+4 >= n: err(f, ln, 'if data entity missing args', line); return
                        check_sel(toks[i+3], f, ln, line); check_path(toks[i+4], f, ln, line); i += 5
                    elif sub == 'storage':
                        if i+4 >= n: err(f, ln, 'if data storage missing args', line); return
                        check_nbt_tag(toks[i+3], f, ln, line); check_path(toks[i+4], f, ln, line); i += 5
                    else:
                        err(f, ln, 'unknown if data target %s' % sub, line); return
                else:
                    err(f, ln, 'unknown execute condition %s' % kind, line); return
            elif t == 'store':
                if i+2 >= n: err(f, ln, 'store missing args', line); return
                if toks[i+1] not in ('result','success'): err(f, ln, 'store bad mode %s' % toks[i+1], line); return
                what = toks[i+2]
                if what == 'score':
                    if i+4 >= n: err(f, ln, 'store score missing args', line); return
                    check_score_holder(toks[i+3], toks[i+4], f, ln, line); i += 5
                elif what == 'bossbar':
                    if i+4 >= n: err(f, ln, 'store bossbar missing args', line); return
                    i += 5
                elif what in ('block','entity','storage'):
                    if what == 'block':
                        if i+8 >= n or not check_coords(toks[i+3:i+6], f, ln, line): return
                        check_path(toks[i+6], f, ln, line); ty, sc = toks[i+7], toks[i+8]; i += 9
                    elif what == 'entity':
                        if i+6 >= n: err(f, ln, 'store entity missing args', line); return
                        check_sel(toks[i+3], f, ln, line); check_path(toks[i+4], f, ln, line); ty, sc = toks[i+5], toks[i+6]; i += 7
                    else:
                        if i+6 >= n: err(f, ln, 'store storage missing args', line); return
                        check_nbt_tag(toks[i+3], f, ln, line); check_path(toks[i+4], f, ln, line); ty, sc = toks[i+5], toks[i+6]; i += 7
                    if ty not in ('byte','short','int','long','float','double'): err(f, ln, 'store bad type %s' % ty, line)
                    if not NUM.match(sc): err(f, ln, 'store bad scale %s' % sc, line)
                else:
                    err(f, ln, 'unknown store target %s' % what, line); return
            else:
                err(f, ln, 'unknown execute subcommand %s' % t, line); return
        err(f, ln, 'execute without run', line); return

    if c == 'function':
        if not a: err(f, ln, 'function missing name', line); return
        fn = a[0]; fn = fn.replace('darkrpg:', '', 1) if fn.startswith('darkrpg:') else fn
        if fn.startswith('darkrpg:'): err(f, ln, 'bad function prefix', line)
        if fn not in fns: err(f, ln, 'undefined function %s' % a[0], line)
    elif c == 'schedule':
        if len(a) < 3 or a[0] != 'function': err(f, ln, 'bad schedule syntax', line); return
        fn = a[1].replace('darkrpg:', '', 1) if a[1].startswith('darkrpg:') else a[1]
        if fn not in fns: err(f, ln, 'schedule undefined function %s' % a[1], line)
        if not re.match(r'^\d+[tds]?$', a[2]): err(f, ln, 'bad schedule time %s' % a[2], line)
        if len(a) > 3 and a[3] not in ('append','replace'): err(f, ln, 'bad schedule mode %s' % a[3], line)
    elif c == 'scoreboard':
        if len(a) < 2: err(f, ln, 'scoreboard missing args', line); return
        if a[0] == 'objectives':
            if a[1] == 'add':
                if len(a) != 4: err(f, ln, 'objectives add args', line)
                elif a[3] not in ('dummy','trigger','deathCount','playerKillCount','totalKillCount','health','food','air','armor','xp','level','points') and ':' not in a[3] and not a[3].startswith('minecraft.'):
                    err(f, ln, 'bad criteria %s' % a[3], line)
            elif a[1] in ('remove','setdisplay','modify'):
                pass
            else: err(f, ln, 'unknown objectives sub %s' % a[1], line)
        elif a[0] == 'players':
            op = a[1]
            if op in ('set','add','remove'):
                if len(a) < 5: err(f, ln, 'scoreboard players %s args' % op, line); return
                check_score_holder(a[2], a[3], f, ln, line)
                if not INT.match(a[4]): err(f, ln, 'scoreboard %s not int: %s' % (op, a[4]), line)
            elif op == 'reset':
                if len(a) < 3: err(f, ln, 'reset args', line); return
                check_score_holder(a[2], a[3] if len(a) > 3 else None, f, ln, line) if len(a) > 3 else None
            elif op == 'get':
                if len(a) != 4: err(f, ln, 'get args', line); return
                check_score_holder(a[2], a[3], f, ln, line)
            elif op == 'enable':
                pass
            elif op == 'display':
                pass
            elif op == 'random':
                if len(a) < 6: err(f, ln, 'random args', line); return
                check_score_holder(a[2], a[3], f, ln, line)
                if not INT.match(a[4]) or not INT.match(a[5]): err(f, ln, 'random bounds', line)
            elif op == 'operation':
                if len(a) < 7: err(f, ln, 'operation args', line); return
                check_score_holder(a[2], a[3], f, ln, line)
                if a[4] not in OPS: err(f, ln, 'bad operation %s' % a[4], line)
                check_score_holder(a[5], a[6], f, ln, line)
            else: err(f, ln, 'unknown scoreboard players sub %s' % op, line)
        else: err(f, ln, 'unknown scoreboard sub %s' % a[0], line)
    elif c == 'tag':
        if len(a) != 3 or a[1] not in ('add','remove'): err(f, ln, 'bad tag syntax', line); return
        if a[0].startswith('@'): check_sel(a[0], f, ln, line)
        if not re.match(r'^[A-Za-z0-9_.\-+]+$', a[2]): err(f, ln, 'bad tag name %s' % a[2], line)
    elif c == 'data':
        if len(a) < 2: err(f, ln, 'data args', line); return
        op = a[0]
        def target(idx):
            if idx >= len(a): return None, idx
            t = a[idx]
            if t == 'block':
                if idx+4 >= len(a) or not check_coords(a[idx+1:idx+4], f, ln, line): return None, len(a)
                return a[idx+4], idx+5
            if t == 'entity':
                if idx+2 >= len(a): err(f, ln, 'data entity missing', line); return None, len(a)
                check_sel(a[idx+1], f, ln, line); return a[idx+2], idx+3
            if t == 'storage':
                if idx+2 >= len(a): err(f, ln, 'data storage missing', line); return None, len(a)
                check_nbt_tag(a[idx+1], f, ln, line); return a[idx+2], idx+3
            err(f, ln, 'bad data target %s' % t, line); return None, len(a)
        if op == 'get':
            path, j = target(1)
            if path is not None: check_path(path, f, ln, line)
            if j < len(a) and not NUM.match(a[j]): check_path(a[j], f, ln, line); j += 1
            if j < len(a) and not NUM.match(a[j]): err(f, ln, 'data get scale %s' % a[j], line)
        elif op == 'merge':
            path, j = target(1)
            if j >= len(a): err(f, ln, 'data merge missing nbt', line); return
            try:
                v = snbt_full(' '.join(a[j:]))
                if not isinstance(v, dict): err(f, ln, 'data merge value not compound', line)
            except SnbtError as e: err(f, ln, 'data merge bad nbt: %s' % e, line)
        elif op == 'remove':
            path, j = target(1)
            if path is not None: check_path(path, f, ln, line)
        elif op == 'modify':
            path, j = target(1)
            if path is not None: check_path(path, f, ln, line)
            if j >= len(a): err(f, ln, 'data modify missing action', line); return
            act = a[j]; j += 1
            if act == 'set':
                if j >= len(a) or a[j] not in ('value','from'): err(f, ln, 'data modify set bad source', line); return
                kind = a[j]; j += 1
                if kind == 'value':
                    try: snbt_full(' '.join(a[j:]))
                    except SnbtError as e: err(f, ln, 'data modify value bad nbt: %s' % e, line)
                else:
                    p2, _ = target(j)
                    if p2 is not None: check_path(p2, f, ln, line)
            elif act in ('append','prepend'):
                if j >= len(a) or a[j] not in ('value','from'): err(f, ln, 'data modify %s bad source' % act, line); return
                kind = a[j]; j += 1
                if kind == 'value':
                    try: snbt_full(' '.join(a[j:]))
                    except SnbtError as e: err(f, ln, 'data modify value bad nbt: %s' % e, line)
                else:
                    p2, _ = target(j)
                    if p2 is not None: check_path(p2, f, ln, line)
            elif act == 'insert':
                if j >= len(a) or not INT.match(a[j]): err(f, ln, 'data modify insert bad index', line); return
                j += 1
                if j >= len(a) or a[j] not in ('value','from'): err(f, ln, 'data modify insert bad source', line); return
                kind = a[j]; j += 1
                if kind == 'value':
                    try: snbt_full(' '.join(a[j:]))
                    except SnbtError as e: err(f, ln, 'data modify value bad nbt: %s' % e, line)
                else:
                    p2, _ = target(j)
                    if p2 is not None: check_path(p2, f, ln, line)
            else:
                err(f, ln, 'unknown data modify action %s' % act, line)
        else: err(f, ln, 'unknown data sub %s' % op, line)
    elif c == 'summon':
        if not a: err(f, ln, 'summon missing entity', line); return
        short = a[0].split(':')[-1] if ':' in a[0] else a[0]
        if ':' not in a[0] and a[0] not in ('marker','armor_stand','item','villager'):
            err(f, ln, 'summon entity without namespace? %s' % a[0], line)
        check_entity(a[0], f, ln, line)
        rest = a[1:]
        if rest and is_coord(rest[0]):
            if not check_coords(rest[:3], f, ln, line): return
            rest = rest[3:]
        if rest:
            try:
                d = snbt_full(' '.join(rest))
                if not isinstance(d, dict): err(f, ln, 'summon nbt not compound', line)
                else: validate_entity_nbt(a[0], d, f, ln, line)
            except SnbtError as e: err(f, ln, 'summon nbt parse: %s' % e, line)
    elif c == 'give':
        if len(a) < 2: err(f, ln, 'give args', line); return
        tgt, item = a[0], a[1]
        if tgt.startswith('@'): check_sel(tgt, f, ln, line)
        check_item(item, f, ln, line)
        if len(a) > 2:
            # count appended as separate token only if no nbt? with NBT count is inside item string
            if not (INT.match(a[2]) or a[2] == '0'): err(f, ln, 'give bad count %s' % a[2], line)
        if len(a) > 3: err(f, ln, 'give extra args: %s' % ' '.join(a[3:])[:40], line)
    elif c == 'clear':
        if not a: err(f, ln, 'clear missing targets', line); return
        if a[0].startswith('@'): check_sel(a[0], f, ln, line)
        if len(a) > 1: check_item(a[1], f, ln, line)
        if len(a) > 3: err(f, ln, 'clear extra args', line)
        for x in a[2:3]:
            if not INT.match(x): err(f, ln, 'clear bad count %s' % x, line)
    elif c == 'setblock':
        if len(a) < 4: err(f, ln, 'setblock args', line); return
        if not check_coords(a[0:3], f, ln, line): return
        check_block(a[3], f, ln, line)
        if len(a) > 4 and a[4] not in ('destroy','keep','replace'): err(f, ln, 'setblock bad mode %s' % a[4], line)
        if len(a) > 5: err(f, ln, 'setblock extra args', line)
    elif c == 'fill':
        if len(a) < 7: err(f, ln, 'fill args', line); return
        if not all(is_coord(x) for x in a[0:6]): err(f, ln, 'fill bad coords', line); return
        check_block(a[6], f, ln, line)
        if len(a) > 7 and a[7] not in ('destroy','hollow','keep','outline','replace'): err(f, ln, 'fill bad mode %s' % a[7], line)
        if len(a) > 8:
            if a[7] != 'replace': err(f, ln, 'fill filter without replace', line)
            check_block(a[8], f, ln, line)
        if len(a) > 9: err(f, ln, 'fill extra args', line)
    elif c in ('tp','teleport'):
        if not a: err(f, ln, 'tp args', line); return
        if a[0].startswith('@'): check_sel(a[0], f, ln, line)
        rot_ok = all(NUM.match(x) for x in a[-2:]) if len(a) >= 2 else False
        # coarse check only
    elif c == 'tellraw':
        if len(a) < 2: err(f, ln, 'tellraw args', line); return
        if a[0].startswith('@'): check_sel(a[0], f, ln, line)
        try:
            j = json.loads(' '.join(a[1:]))
            check_json_text(j, f, ln, line)
        except Exception as e: err(f, ln, 'tellraw bad json: %s' % e, line)
    elif c == 'title':
        if len(a) < 2: err(f, ln, 'title args', line); return
        if a[0].startswith('@'): check_sel(a[0], f, ln, line)
        sub = a[1]
        if sub in ('title','subtitle','actionbar'):
            try:
                j = json.loads(' '.join(a[2:]))
                check_json_text(j, f, ln, line)
            except Exception as e: err(f, ln, 'title bad json: %s' % e, line)
        elif sub == 'times':
            if len(a) != 5 or not all(INT.match(x) for x in a[2:5]): err(f, ln, 'title times args', line)
        elif sub == 'reset': pass
        else: err(f, ln, 'title unknown sub %s' % sub, line)
    elif c == 'kill':
        if len(a) > 1: err(f, ln, 'kill extra args', line)
        if a and a[0].startswith('@'): check_sel(a[0], f, ln, line)
    elif c == 'tag': pass
    elif c == 'forceload':
        if not a: err(f, ln, 'forceload args', line); return
        if a[0] in ('add','remove'):
            if len(a) not in (3,5): err(f, ln, 'forceload args count %s' % len(a), line); return
            nums = a[1:]
            if not all(INT.match(x) for x in nums): err(f, ln, 'forceload non-int', line); return
            if len(nums) == 4:
                x1, z1, x2, z2 = map(int, nums)
                if a[0] == 'add':
                    cx = abs(x2//16 - x1//16) + 1; cz = abs(z2//16 - z1//16) + 1
                    if cx*cz > 256: err(f, ln, 'forceload %d chunks >256' % (cx*cz), line)
                if x1 > x2 or z1 > z2: warn(f, ln, 'forceload inverted range', line)
            elif len(nums) == 2:
                pass
            else: err(f, ln, 'forceload expects 2 or 4 coords', line)
        elif a[0] == 'query': pass
        else: err(f, ln, 'forceload bad sub %s' % a[0], line)
    elif c == 'spreadplayers':
        if len(a) >= 1 and a[0] == 'center':
            pass
        else:
            # center can be x z or x y z? 1.20.1 accepts Vec2 center (2 args) or column pos
            rest = a
            # find targets selector at end
            if not rest or not rest[-1].startswith('@'): err(f, ln, 'spreadplayers missing targets', line); return
            check_sel(rest[-1], f, ln, line)
            mid = rest[:-1]
            ok = False
            if mid and mid[-1] in ('true','false') and len(mid) in (5, 6) and all(NUM.match(x) for x in mid[2:-1]) and all((is_coord(x) or NUM.match(x)) for x in mid[:2]):
                ok = True
            if not ok: err(f, ln, 'spreadplayers bad args (%d): %s' % (len(a), ' '.join(a[:5])), line)
    elif c == 'place':
        if len(a) >= 2 and a[0] == 'jigsaw':
            if len(a) < 6: err(f, ln, 'place jigsaw args', line); return
            if not re.match(r'^[a-z0-9_.\-]+:[a-z0-9_./\-]+$', a[1]): err(f, ln, 'place jigsaw bad pool', line)
            if not re.match(r'^[a-z0-9_.\-]+:[a-z0-9_./\-]+$', a[2]): err(f, ln, 'place jigsaw bad start', line)
            if not INT.match(a[3]) or int(a[3]) > 20: err(f, ln, 'place jigsaw bad depth', line)
            if not check_coords(a[4:7], f, ln, line): return
            if len(a) != 7: err(f, ln, 'place jigsaw extra args', line)
            check_jigsaw(a[1], a[2], f, ln, line)
        elif len(a) >= 5 and a[0] == 'template':
            if not re.match(r'^[a-z0-9_.\-]+:[a-z0-9_./\-]+$', a[1]): err(f, ln, 'place template bad id', line)
            if not check_coords(a[2:5], f, ln, line): return
            # verify template exists as structure nbt in any datapack or jar
            tns, tpath = a[1].split(':', 1); found = False
            for dpn in os.listdir(os.path.join(ROOT, 'config', 'paxi', 'datapacks')):
                if os.path.exists(os.path.join(ROOT, 'config', 'paxi', 'datapacks', dpn, 'data', tns, 'structures', tpath + '.nbt')): found = True
            if not found: err(f, ln, 'place template structure not found: %s' % a[1], line)
        else: err(f, ln, 'unknown place sub', line)
    elif c == 'waystones':
        if len(a) < 4 or a[0] != 'place': err(f, ln, 'waystones args', line); return
        if not check_coords(a[1:4], f, ln, line): return
        if len(a) < 5: err(f, ln, 'waystones place missing style/name', line); return
        if a[4] not in ('waystone','mossy_waystone','sandy_waystone','blackstone_waystone','deepslate_waystone','end_stone_waystone','warp_plate','portstone','sharestone') and ':' not in a[4]:
            warn(f, ln, 'waystones unknown style %s' % a[4], line)
        if len(a) < 6: err(f, ln, 'waystones place missing name', line)
    elif c == 'easy_npc':
        if len(a) >= 4 and a[0] == 'preset' and a[1] == 'import_new':
            if a[2] not in ('data','file','preset'): err(f, ln, 'easy_npc import_new bad source %s' % a[2], line)
            rl = a[3]
            if a[2] == 'data' and not a[4:]: err(f, ln, 'easy_npc import_new missing pos', line)
            if len(a) > 7: err(f, ln, 'easy_npc import_new extra args', line)
        elif len(a) >= 2 and a[0] == 'preset' and a[1] in ('import','export'):
            pass
        else:
            warn(f, ln, 'easy_npc unvalidated syntax: %s' % ' '.join(a)[:70], line)
    elif c == 'worldborder':
        if not a: err(f, ln, 'worldborder args', line); return
        if a[0] == 'center':
            if len(a) != 3 or not NUM.match(a[1]) or not NUM.match(a[2]): err(f, ln, 'worldborder center args', line)
        elif a[0] == 'size':
            if len(a) not in (2,4) and not (len(a)==3): err(f, ln, 'worldborder size args', line)
        elif a[0] in ('add','damage','warning','get','set'): pass
        else: err(f, ln, 'worldborder unknown sub %s' % a[0], line)
    elif c == 'setworldspawn':
        if a and not check_coords(a[:3], f, ln, line): return
        if len(a) > 4: err(f, ln, 'setworldspawn args', line)
    elif c == 'spawnpoint':
        # spawnpoint [targets] [pos] [angle]
        if a and a[0].startswith('@'):
            check_sel(a[0], f, ln, line); a = a[1:]
        if a and not check_coords(a[:3], f, ln, line): return
        if len(a) > 4: err(f, ln, 'spawnpoint args', line)
    elif c == 'time':
        if len(a) < 2 or a[0] not in ('set','add','query'): err(f, ln, 'time args', line)
    elif c == 'xp':
        if len(a) < 3 or a[0] not in ('add','set','query'): err(f, ln, 'xp args', line)
        if a[0] in ('add','set'):
            if a[1].startswith('@'): check_sel(a[1], f, ln, line)
            if not INT.match(a[2]): err(f, ln, 'xp amount', line)
    elif c == 'item':
        # item replace entity <targets> <slot> with <item> [count]  | from entity ...
        if len(a) >= 5 and a[0] == 'replace' and a[1] == 'entity':
            check_sel(a[2], f, ln, line)
            if a[4] == 'with':
                if len(a) < 6: err(f, ln, 'item replace with missing item', line); return
                check_item(a[5], f, ln, line)
                if len(a) > 6 and not INT.match(a[6]): err(f, ln, 'item replace bad count', line)
            elif a[4] == 'from':
                if len(a) < 7 or a[5] != 'entity': err(f, ln, 'item replace from syntax', line); return
                check_sel(a[6], f, ln, line)
            else: err(f, ln, 'item replace bad source', line)
        else: warn(f, ln, 'item unvalidated syntax: %s' % ' '.join(a)[:60], line)
    elif c == 'particle':
        if len(a) < 4: err(f, ln, 'particle args', line); return
        if not check_coords(a[1:4], f, ln, line): return
    elif c == 'effect':
        if len(a) >= 3 and a[0] == 'give':
            if a[1].startswith('@'): check_sel(a[1], f, ln, line)
            if a[2] not in EFFECTS and a[2].replace('minecraft:','') not in EFFECTS:
                warn(f, ln, 'unknown effect %s' % a[2], line)
        else: warn(f, ln, 'effect unvalidated: %s' % ' '.join(a)[:60], line)
    else:
        err(f, ln, 'unvalidated command %s' % c, line)

def check_json_text(j, f, ln, line):
    COLORS = {'black','dark_blue','dark_green','dark_aqua','dark_red','dark_purple','gold','gray','dark_gray','blue','green','aqua','red','light_purple','yellow','white'}
    def walk(x):
        if isinstance(x, list):
            for y in x: walk(y)
        elif isinstance(x, dict):
            if 'color' in x and x['color'] not in COLORS:
                err(f, ln, 'bad text color %s' % x['color'], line)
            for k in ('text','extra','translate','with','score','selector','keybind','nbt','bold','italic','underlined','strikethrough','obfuscated','clickEvent','hoverEvent','font','insertion'):
                if k in x: pass
            if 'extra' in x: walk(x['extra'])
            if 'with' in x: walk(x['with'])
    walk(j)

JIG_CACHE = {}
def check_jigsaw(pool, start, f, ln, line):
    if pool in JIG_CACHE: return JIG_CACHE[pool]
    ok = True
    ns, path = pool.split(':', 1)
    found = None
    for dpn in os.listdir(os.path.join(ROOT, 'config', 'paxi', 'datapacks')):
        p = os.path.join(ROOT, 'config', 'paxi', 'datapacks', dpn, 'data', ns, 'worldgen', 'template_pool', path + '.json')
        if os.path.exists(p):
            found = p; break
    if not found:
        warn(f, ln, 'jigsaw pool file not found (may be external structure): %s' % pool, line)
    else:
        try:
            j = json.load(open(found, encoding='utf-8'))
            locs = [e['element']['location'] for e in j.get('elements', []) if isinstance(e, dict) and isinstance(e.get('element'), dict) and 'location' in e['element']]
            nbt_ok = False
            for loc in locs:
                lns, lpath = loc.split(':', 1)
                for dpn in os.listdir(os.path.join(ROOT, 'config', 'paxi', 'datapacks')):
                    np_ = os.path.join(ROOT, 'config', 'paxi', 'datapacks', dpn, 'data', lns, 'structures', lpath + '.nbt')
                    if os.path.exists(np_):
                        import gzip; data = gzip.open(np_, 'rb').read()
                        if start.split(':')[-1].encode() in data: nbt_ok = True
                if nbt_ok: break
            if not nbt_ok: ok = False
        except Exception:
            pass
    JIG_CACHE[pool] = ok
    if not ok: err(f, ln, 'jigsaw start %s not found in start pool element %s' % (start, pool), line)

def validate_entity_nbt(eid, d, f, ln, line):
    if eid.split(':')[-1] == 'villager':
        vd = d.get('VillagerData')
        if not isinstance(vd, dict): err(f, ln, 'villager without VillagerData', line); return
        prof = str(vd.get('profession', ''))
        if prof and prof not in ('minecraft:none','minecraft:armorer','minecraft:butcher','minecraft:cartographer','minecraft:cleric','minecraft:farmer','minecraft:fisherman','minecraft:fletcher','minecraft:leatherworker','minecraft:librarian','minecraft:mason','minecraft:nitwit','minecraft:shepherd','minecraft:toolsmith','minecraft:weaponsmith') and not prof.startswith('modded'):
            warn(f, ln, 'unknown villager profession %s' % prof, line)
        if 'level' in vd and not (0 <= int(str(vd['level']).rstrip('bBsSlL')) <= 5):
            err(f, ln, 'villager level out of range', line)
        offers = d.get('Offers')
        if offers is not None:
            if not isinstance(offers, dict) or not isinstance(offers.get('Recipes'), list):
                err(f, ln, 'Offers.Recipes not list', line); return
            for r in offers['Recipes']:
                if not isinstance(r, dict): err(f, ln, 'recipe not compound', line); continue
                for side in ('buy','sell'):
                    if side in r:
                        it = r[side]
                        if not isinstance(it, dict) or 'id' not in it:
                            err(f, ln, 'recipe %s missing id' % side, line)
                        else:
                            iid = str(it['id'])
                            if iid not in ITEMS: warn(f, ln, 'recipe unknown item %s' % iid, line)
                            cnt = str(it.get('Count', '1b')).rstrip('bBsSlL')
                            if 'Count' in it and not (1 <= int(cnt) <= 64): err(f, ln, 'recipe bad Count %s' % cnt, line)
                for k in ('buyB',):
                    if k in r and (not isinstance(r[k], dict) or 'id' not in r[k]): err(f, ln, 'recipe buyB bad', line)
                for k, typ in [('maxUses','int'),('xp','int'),('specialPrice','int'),('demand','int')]:
                    if k in r and not re.match(r'^-?\d+$', str(r[k])): err(f, ln, 'recipe bad %s %r' % (k, r[k]), line)
    for k in ('ActiveEffects','active_effects'):
        if k in d:
            for ef in d[k] if isinstance(d[k], list) else []:
                if isinstance(ef, dict):
                    iid = str(ef.get('Id', ef.get('id', '')))
                    if iid and iid.replace('minecraft:','') not in EFFECTS and ':' not in iid: warn(f, ln, 'unknown effect id %s' % iid, line)
    if 'Attributes' in d:
        for at in d['Attributes'] if isinstance(d['Attributes'], list) else []:
            if isinstance(at, dict) and 'Name' not in at: err(f, ln, 'Attributes entry without Name', line)
    if 'HandItems' in d or 'ArmorItems' in d:
        for k in ('HandItems','ArmorItems'):
            for it in d.get(k, []):
                if isinstance(it, dict) and 'id' in it:
                    iid = str(it['id'])
                    if iid not in ITEMS: warn(f, ln, '%s unknown item %s' % (k, iid), line)
    if 'Passengers' in d:
        for ps in d['Passengers'] if isinstance(d['Passengers'], list) else []:
            if isinstance(ps, dict) and 'id' in ps: check_entity(str(ps['id']), f, ln, line)
    if 'TileX' in d and 'id' in d:
        pass

# ---- run over all functions ----
for name, lines in sorted(fns.items()):
    for ln, raw in enumerate(lines, 1):
        l = raw.strip()
        if not l or l.startswith('#'): continue
        toks = split_top(l)
        if toks[0].startswith('/'): toks[0] = toks[0][1:]
        validate_cmd(toks, name, ln, l)

print('functions:', len(fns), 'errors:', len(errors), 'warnings:', len(warns))
for e in errors[:60]: print('ERR', e)
if len(errors) > 60: print('... %d more errors' % (len(errors) - 60))
wc = collections.Counter(re.sub(r'.*?\d+ ', '', w).split('|')[0].strip().split(' ')[0:3].__str__() for w in warns)
for w in warns[:35]: print('WARN', w)
if len(warns) > 35: print('... %d more warnings' % (len(warns) - 35))
