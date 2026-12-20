# -*- coding: utf-8 -*-
"""Machine-fill missing ru_ru keys for selected mods into DarkRPG_RU resource pack."""
import os, sys, json, zipfile, re, time, urllib.request, urllib.parse
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
MODS = os.path.join(ROOT, 'mods')
RP = os.path.join(ROOT, 'resourcepacks', 'DarkRPG_RU', 'assets')
NS_FILTER = {'mowziesmobs','simplyswords','xaeroworldmap','xaerominimap','ctov','easy_npc','easy_npc_config_ui','epicfight','epicskills','irons_spellbooks','irons_lib','deeperdarker','cataclysm','iceandfire','magistuarmory'}
# collect lang dicts from jars
jar_en, jar_ru = {}, {}
bad_ru = set()
for f in os.listdir(MODS):
    if not f.endswith('.jar'): continue
    try: z = zipfile.ZipFile(os.path.join(MODS, f))
    except Exception: continue
    for n in z.namelist():
        m = re.match(r'assets/([^/]+)/lang/(en_us|ru_ru)\.json$', n)
        if not m or m.group(1) not in NS_FILTER: continue
        ns, loc = m.group(1), m.group(2)
        try: d = json.loads(z.read(n).decode('utf-8'))
        except Exception:
            if loc == 'ru_ru': bad_ru.add(ns)
            continue
        if loc == 'en_us': jar_en.setdefault(ns, {}).update(d)
        else: jar_ru.setdefault(ns, {}).update(d)
def rp_path(ns): return os.path.join(RP, ns, 'lang', 'ru_ru.json')
missing = {}
for ns in sorted(NS_FILTER):
    en = jar_en.get(ns, {})
    if not en: continue
    cur = {}
    p = rp_path(ns)
    if os.path.exists(p):
        try: cur = json.load(open(p, encoding='utf-8'))
        except Exception: cur = {}
    if ns in bad_ru: jar_ru[ns] = {}
    base = dict(jar_ru.get(ns, {})); base.update(cur)
    miss = {k: v for k, v in en.items() if k not in base and v}
    if miss: missing[ns] = miss
print('missing counts:', {k: len(v) for k, v in missing.items()}, 'total', sum(len(v) for v in missing.values()))
SEP = '\n@@@\n'
PH = re.compile(r'%(?:\d+\$)?[sdif]|§[0-9a-fk-or]')
def protect(s):
    toks = []
    def rep(m):
        toks.append(m.group(0)); return '⟦%d⟧' % (len(toks) - 1)
    out = PH.sub(rep, s)
    out = out.replace('\n', '[[NL]]')
    return out, toks
def restore(s, toks):
    for i, t in enumerate(toks):
        s = s.replace('⟦%d⟧' % i, t)
        s = s.replace(' [ %d ] ' % i, t).replace('[%d]' % i, t)
    return s.replace('[[NL]]', '\n').replace('[[ NL ]]', '\n')
def translate_batch(texts):
    q = SEP.join(texts)
    url = 'https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=ru&dt=t&q=' + urllib.parse.quote(q)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    raw = urllib.request.urlopen(req, timeout=25).read()
    d = json.loads(raw)
    res = ''.join(part[0] for part in d[0] if part and part[0])
    parts = [p.strip('\n') for p in res.split('@@@')]
    return parts
def translate_all(pairs):
    out = {}
    B = 28
    for i in range(0, len(pairs), B):
        chunk = pairs[i:i+B]
        srcs = []
        for k, v in chunk:
            pv, toks = protect(v)
            srcs.append(pv)
        for attempt in range(3):
            try:
                parts = translate_batch(srcs)
                if len(parts) == len(chunk):
                    for (k, v), tr in zip(chunk, parts):
                        _, toks = protect(v)
                        tv = restore(tr.strip(), toks)
                        # validate placeholders count / formatting
                        if sorted(PH.findall(tv)) != sorted(PH.findall(v)):
                            tv = v
                        out[k] = tv
                    break
                else:
                    # fallback smaller batches of 1..?
                    if attempt == 2:
                        for k, v in chunk: out[k] = v
                    else:
                        time.sleep(1)
            except Exception as e:
                if attempt == 2:
                    for k, v in chunk: out[k] = v
                else:
                    time.sleep(2)
        time.sleep(0.15)
    return out
total = 0
for ns, miss in missing.items():
    pairs = list(miss.items())
    tr = translate_all(pairs)
    p = rp_path(ns); os.makedirs(os.path.dirname(p), exist_ok=True)
    cur = {}
    if os.path.exists(p):
        try: cur = json.load(open(p, encoding='utf-8'))
        except Exception: cur = {}
    cur.update(tr)
    json.dump(cur, open(p, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=2)
    total += len(tr)
    print('wrote', ns, len(tr), 'keys, total file', len(cur))
print('done translated', total)
