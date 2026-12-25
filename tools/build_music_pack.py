# -*- coding: utf-8 -*-
"""Build DarkRPG_Music resource pack: replaces vanilla music and music discs with dark fantasy tracks
by Kevin MacLeod (incompetech.com, CC BY 4.0)."""
import os, io, json, time, urllib.request, urllib.parse, hashlib, sys
import concurrent.futures as cf
import numpy as np
import soundfile as sf

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
GAME = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
PACK = os.path.join(GAME, 'resourcepacks', 'DarkRPG_Music')
SOUNDS = os.path.join(PACK, 'assets', 'minecraft', 'sounds')
OUTDIR = os.path.join(SOUNDS, 'music', 'darkrpg')
CACHE = os.path.join(os.environ['LOCALAPPDATA'], 'Temp', 'opencode', 'music_cache')
os.makedirs(OUTDIR, exist_ok=True); os.makedirs(CACHE, exist_ok=True)

# slug -> exact incompetech title
TRACKS = {
 'lost_frontier': 'Lost Frontier',
 'ritual': 'Ritual',
 'oppressive_gloom': 'Oppressive Gloom',
 'the_pyre': 'The Pyre',
 'dragon_and_toast': 'Dragon and Toast',
 'heavy_heart': 'Heavy Heart',
 'teller_of_the_tales': 'Teller of the Tales',
 'folk_round': 'Folk Round',
 'moorland': 'Moorland',
 'decline': 'Decline',
 'crusade': 'Crusade',
 'final_battle_dark_wizards': 'Final Battle of the Dark Wizards',
 'the_descent': 'The Descent',
 'firesong': 'Firesong',
 'halls_of_the_undead': 'Halls of the Undead',
 'darkness_is_coming': 'Darkness is Coming',
 'malicious': 'Malicious',
 'lightless_dawn': 'Lightless Dawn',
 'echoes_of_time': 'Echoes of Time',
 'long_note_three': 'Long Note Three',
 'interloper': 'Interloper',
 'virtutes_instrumenti': 'Virtutes Instrumenti',
 'ossuary_5_rest': 'Ossuary 5 - Rest',
 'immersed': 'Immersed',
 'dark_walk': 'Dark Walk',
 'the_other_side_of_the_door': 'The Other Side of the Door',
 'rites': 'Rites',
 'achaidh_cheide': 'Achaidh Cheide',
 'gloom_horizon': 'Gloom Horizon',
 'angevin_b': 'Angevin B',
 'the_chamber': 'The Chamber',
 'agnus_dei_x': 'Agnus Dei X',
 'darkening_developments': 'Darkening Developments',
 'crypto': 'Crypto',
 'five_armies': 'Five Armies',
 'devastation_and_revenge': 'Devastation and Revenge',
 'the_house_of_leaves': 'The House of Leaves',
 'tenebrous_act_one': 'Tenebrous Brothers Carnival - Act One',
}

OVERWORLD = ['lost_frontier','ritual','oppressive_gloom','the_pyre','dragon_and_toast','heavy_heart','teller_of_the_tales','folk_round','moorland','decline']
CREATIVE = ['the_other_side_of_the_door','teller_of_the_tales','folk_round','angevin_b','heavy_heart','decline']
MENU = ['crusade','final_battle_dark_wizards','the_descent']
NETHER = ['firesong','halls_of_the_undead','darkness_is_coming','malicious']
END = ['lightless_dawn','echoes_of_time','long_note_three']
WATER = ['ossuary_5_rest','immersed']
DISC = {
 'music_disc.13': 'dark_walk',
 'music_disc.cat': 'the_other_side_of_the_door',
 'music_disc.blocks': 'rites',
 'music_disc.chirp': 'achaidh_cheide',
 'music_disc.far': 'gloom_horizon',
 'music_disc.mall': 'angevin_b',
 'music_disc.mellohi': 'the_chamber',
 'music_disc.stal': 'agnus_dei_x',
 'music_disc.strad': 'darkening_developments',
 'music_disc.ward': 'crypto',
 'music_disc.11': 'five_armies',
 'music_disc.wait': 'devastation_and_revenge',
 'music_disc.pigstep': 'darkness_is_coming',
 'music_disc.otherside': 'malicious',
 'music_disc.5': 'the_house_of_leaves',
 'music_disc.relic': 'tenebrous_act_one',
}

def fetch_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 darkrpg-music'})
    return json.load(urllib.request.urlopen(req, timeout=40))

print('loading catalog...', flush=True)
catalog = fetch_json('https://incompetech.com/music/royalty-free/pieces.json')
by_title = {p['title']: p for p in catalog}
missing = [t for t in TRACKS.values() if t not in by_title]
if missing:
    raise SystemExit('missing titles: %s' % missing)
print('catalog ok, titles:', len(TRACKS), flush=True)

def slug_for(title):
    for s, t in TRACKS.items():
        if t == title: return s
    raise KeyError(title)

def download(slug):
    title = TRACKS[slug]
    p = by_title[title]
    fn = p['filename']
    dest = os.path.join(CACHE, slug + '.mp3')
    if os.path.exists(dest) and os.path.getsize(dest) > 500000:
        return slug, True, os.path.getsize(dest), 'cached'
    url = 'https://incompetech.com/music/royalty-free/mp3-royaltyfree/' + urllib.parse.quote(fn)
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 darkrpg-music'})
            data = urllib.request.urlopen(req, timeout=120).read()
            if len(data) < 50000: raise ValueError('too small %d' % len(data))
            with open(dest, 'wb') as f: f.write(data)
            return slug, True, len(data), url
        except Exception as e:
            err = str(e); time.sleep(2)
    return slug, False, 0, err

print('downloading...', flush=True)
t0 = time.time()
with cf.ThreadPoolExecutor(max_workers=4) as ex:
    for slug, ok, size, info in ex.map(download, list(TRACKS)):
        print(('DL OK ' if ok else 'DL FAIL ') + slug + ' ' + str(round(size/1048576,2)) + 'MB ' + str(info)[:80], flush=True)
print('downloads done in %.1fs' % (time.time()-t0), flush=True)

def convert(slug):
    src = os.path.join(CACHE, slug + '.mp3')
    dst = os.path.join(OUTDIR, slug + '.ogg')
    if os.path.exists(dst) and os.path.getsize(dst) > 100000:
        return slug, True, os.path.getsize(dst), 'cached'
    try:
        data, sr = sf.read(src, always_2d=True, dtype='float64')
        if data.shape[1] == 1:
            data = np.repeat(data, 2, axis=1)
        # RMS normalization (target ~ -20 dBFS), peak cap
        rms = float(np.sqrt(np.mean(data.astype(np.float64)**2)))
        peak = float(np.max(np.abs(data)))
        gain = (0.10 / rms) if rms > 1e-5 else 1.0
        if peak * gain > 0.92: gain = 0.92 / peak if peak > 0 else 1.0
        data = np.clip(data * gain, -0.99, 0.99).astype(np.float32)
        with sf.SoundFile(dst, 'w', samplerate=sr, channels=2, format='OGG', subtype='VORBIS') as f:
            for i in range(0, len(data), 65536):
                f.write(data[i:i+65536])
        return slug, True, os.path.getsize(dst), 'ok'
    except Exception as e:
        return slug, False, 0, repr(e)

print('converting...', flush=True)
t0 = time.time()
with cf.ThreadPoolExecutor(max_workers=2) as ex:
    for slug, ok, size, info in ex.map(convert, list(TRACKS)):
        print(('CV OK ' if ok else 'CV FAIL ') + slug + ' ' + str(round(size/1048576,2)) + 'MB ' + info, flush=True)
print('convert done in %.1fs' % (time.time()-t0), flush=True)

# ---------- sounds.json ----------
mc_assets = r'C:\Users\komli\AppData\Roaming\.minecraft\assets'
idx = json.load(open(os.path.join(mc_assets, 'indexes', '5.json'), encoding='utf-8'))['objects']
h = idx['minecraft/sounds.json']['hash']
vanilla = json.load(open(os.path.join(mc_assets, 'objects', h[:2], h), encoding='utf-8'))

def snd_list(slugs):
    return [{'name': 'music/darkrpg/' + s, 'stream': True, 'volume': 0.6} for s in slugs]

out = {}
for ev in sorted(vanilla):
    if ev.startswith('music.'):
        if ev == 'music.game' or ev.startswith('music.overworld.'):
            out[ev] = {'sounds': snd_list(OVERWORLD)}
        elif ev == 'music.creative':
            out[ev] = {'sounds': snd_list(CREATIVE)}
        elif ev == 'music.menu':
            out[ev] = {'sounds': snd_list(MENU)}
        elif ev.startswith('music.nether.'):
            out[ev] = {'sounds': snd_list(NETHER)}
        elif ev == 'music.end':
            out[ev] = {'sounds': snd_list(END)}
        elif ev == 'music.dragon':
            out[ev] = {'sounds': snd_list(['interloper'])}
        elif ev == 'music.credits':
            out[ev] = {'sounds': snd_list(['virtutes_instrumenti'])}
        elif ev == 'music.under_water':
            out[ev] = {'sounds': snd_list(WATER)}
        else:
            out[ev] = {'sounds': snd_list(OVERWORLD)}
for ev, slug in DISC.items():
    out[ev] = {'sounds': [{'name': 'music/darkrpg/' + slug, 'stream': True}]}

with io.open(os.path.join(PACK, 'assets', 'minecraft', 'sounds.json'), 'w', encoding='utf-8', newline='\n') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write('\n')

with io.open(os.path.join(PACK, 'pack.mcmeta'), 'w', encoding='utf-8', newline='\n') as f:
    json.dump({'pack': {'pack_format': 15, 'description': 'DarkRPG Music — тёмное фэнтези: фон и пластинки (Kevin MacLeod, CC BY 4.0)'}}, f, ensure_ascii=False, indent=2)
    f.write('\n')

# credits
lines = ['DarkRPG Music — музыка для сборки Dark Fantasy RPG «Последняя гильдия»', '',
         'Все треки: Kevin MacLeod (incompetech.com)',
         'Лицензия: Creative Commons — Attribution 4.0 International (CC BY 4.0)',
         'https://creativecommons.org/licenses/by/4.0/', '', 'Треки в сборке:']
for slug, title in TRACKS.items():
    lines.append('- %s — Kevin MacLeod (incompetech.com), CC BY 4.0' % title)
lines += ['', 'Использование в сборке: замена фоновой музыки Minecraft (меню, Верхний мир, Нижний мир, Край, творчество, под водой, титры, бой с драконом) и всех 16 музыкальных пластинок.']
with io.open(os.path.join(PACK, 'CREDITS_MUSIC.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')

# enable pack in options.txt
op = os.path.join(GAME, 'options.txt')
s = io.open(op, encoding='utf-8').read()
if 'file/DarkRPG_Music' not in s:
    import re
    m = re.search(r'^resourcePacks:(\[.*\])$', s, re.M)
    arr = json.loads(m.group(1))
    if 'file/DarkRPG_Music' not in arr:
        arr.append('file/DarkRPG_Music')
    s = s[:m.start()] + 'resourcePacks:' + json.dumps(arr, ensure_ascii=False) + s[m.end():]
    io.open(op, 'w', encoding='utf-8', newline='\n').write(s)
    print('options.txt updated:', arr, flush=True)
print('DONE', flush=True)
