# -*- coding: utf-8 -*-
"""Deep static inventory of DarkRPG functions/presets."""
import os, sys, re, json, collections
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOT = os.path.join(os.environ['APPDATA'], '.minecraft-darkrpg')
FN = os.path.join(ROOT, 'config', 'paxi', 'datapacks', 'darkrpg-core', 'data', 'darkrpg', 'functions')

def split_top(s):
    """Split by whitespace, keeping quoted strings and {...}/[...] groups intact."""
    out = []; cur = []; depth = 0; q = None; esc = False
    for ch in s:
        if q:
            cur.append(ch)
            if esc: esc = False
            elif ch == '\\': esc = True
            elif ch == q: q = None
        else:
            if ch in ('"', "'"):
                q = ch; cur.append(ch)
            elif ch in '{[':
                depth += 1; cur.append(ch)
            elif ch in '}]':
                depth -= 1; cur.append(ch)
            elif ch.isspace() and depth == 0:
                if cur: out.append(''.join(cur)); cur = []
            else:
                cur.append(ch)
    if cur: out.append(''.join(cur))
    return out

def load_fns():
    fns = {}
    for d, _, fs in os.walk(FN):
        for x in fs:
            if x.endswith('.mcfunction'):
                rel = os.path.relpath(os.path.join(d, x), FN).replace('\\', '/')[:-11]
                fns[rel] = open(os.path.join(d, x), encoding='utf-8').read().splitlines()
    return fns

EXEC_SUBS = {'as','at','positioned','rotated','facing','align','anchored','in','on','summon','if','unless','store','run'}
def split_exec(tokens):
    """Return (list of execute clause groups, final tokens) for a line."""
    assert tokens[0] == 'execute'
    clauses = []; i = 1; n = len(tokens)
    while i < n:
        t = tokens[i]
        if t == 'run':
            return clauses, tokens[i+1:]
        if t not in EXEC_SUBS:
            clauses.append(('?', [t])); i += 1; continue
        if t in ('as','at','positioned','rotated','facing','align','anchored','in','on','summon'):
            if t == 'align':
                clauses.append((t, tokens[i+1:i+2])); i += 2
            elif t == 'positioned':
                if tokens[i+1] == 'as':
                    clauses.append((t, tokens[i+1:i+3])); i += 3
                else:
                    clauses.append((t, tokens[i+1:i+4])); i += 4
            elif t == 'rotated':
                if tokens[i+1] == 'as':
                    clauses.append((t, tokens[i+1:i+3])); i += 3
                else:
                    clauses.append((t, tokens[i+1:i+3])); i += 3
            elif t == 'facing':
                if tokens[i+1] == 'entity':
                    # facing entity <targets> <anchor>
                    clauses.append((t, tokens[i+1:i+4])); i += 4
                else:
                    clauses.append((t, tokens[i+1:i+4])); i += 4
            elif t == 'summon':
                clauses.append((t, tokens[i+1:i+2])); i += 2
            else:
                clauses.append((t, tokens[i+1:i+2])); i += 2
        elif t in ('if','unless'):
            kind = tokens[i+1]
            if kind == 'block':
                clauses.append((t, tokens[i+1:i+6])); i += 6
            elif kind == 'blocks':
                clauses.append((t, tokens[i+1:i+12])); i += 12
            elif kind == 'biome':
                clauses.append((t, tokens[i+1:i+6])); i += 6
            elif kind == 'loaded':
                clauses.append((t, tokens[i+1:i+5])); i += 5
            elif kind == 'dimension':
                clauses.append((t, tokens[i+1:i+3])); i += 3
            elif kind == 'entity':
                clauses.append((t, tokens[i+1:i+3])); i += 3
            elif kind == 'predicate':
                clauses.append((t, tokens[i+1:i+3])); i += 3
            elif kind == 'score':
                if tokens[i+4] == 'matches':
                    clauses.append((t, tokens[i+1:i+6])); i += 6
                else:
                    clauses.append((t, tokens[i+1:i+7])); i += 7
            elif kind == 'data':
                sub = tokens[i+2]
                if sub == 'block':
                    clauses.append((t, tokens[i+1:i+7])); i += 7
                elif sub in ('entity','storage'):
                    clauses.append((t, tokens[i+1:i+5])); i += 5
                else:
                    clauses.append((t + ':data?', tokens[i+1:i+4])); i += 4
            else:
                clauses.append((t + ':' + kind + '?', [kind])); i += 2
        elif t == 'store':
            mode = tokens[i+1]; what = tokens[i+2]
            if what == 'score':
                clauses.append((t, tokens[i+1:i+5])); i += 5
            elif what == 'bossbar':
                clauses.append((t, tokens[i+1:i+5])); i += 5
            elif what == 'block':
                clauses.append((t, tokens[i+1:i+9])); i += 9
            elif what == 'entity':
                clauses.append((t, tokens[i+1:i+7])); i += 7
            elif what == 'storage':
                clauses.append((t, tokens[i+1:i+7])); i += 7
            else:
                clauses.append((t + '?', [mode, what])); i += 3
        else:
            i += 1
    return clauses, []

if __name__ == '__main__':
    fns = load_fns()
    cmds = collections.Counter(); exec_subs = collections.Counter(); exec_kinds = collections.Counter()
    objs_used = collections.Counter(); objs_added = collections.Counter(); criteria = collections.Counter()
    check_players = collections.defaultdict(set)   # objective -> players tested via if/unless score
    assign_players = collections.defaultdict(set)  # objective -> players assigned
    tags_used = collections.Counter(); tags_added = collections.Counter()
    sel_special = collections.Counter()
    fn_calls = collections.Counter(); schedules = collections.Counter()
    summon_ids = collections.Counter(); item_give = collections.Counter(); block_refs = collections.Counter()
    bad_exec = []
    for name, lines in sorted(fns.items()):
        for ln, raw in enumerate(lines, 1):
            l = raw.strip()
            if not l or l.startswith('#'): continue
            toks = split_top(l)
            # check for leading slash
            if toks[0].startswith('/'): print('SLASH', name, ln, l[:100])
            final = toks
            if toks[0] == 'execute':
                clauses, final = split_exec(toks)
                for ck, cv in clauses:
                    exec_subs[ck] += 1
                    if ck == 'if' or ck == 'unless':
                        exec_kinds[cv[0]] += 1
                        if cv[0] == 'score':
                            tgt, obj = cv[1], cv[2]
                            objs_used[obj] += 1
                            check_players[obj].add(tgt)
                            if cv[3] != 'matches':
                                objs_used[cv[5]] += 1
                        elif cv[0] == 'entity':
                            for m in re.finditer(r'tag=!?([a-z0-9_]+)', cv[1]): tags_used[m.group(1)] += 1
                        elif cv[0] == 'block':
                            block_refs[cv[4]] += 1
                        elif cv[0] == 'biome':
                            pass
                    if ck == '?' or ck.endswith('?'):
                        bad_exec.append((name, ln, l[:160]))
                    if ck == 'store' and cv[1] == 'score':
                        assign_players[cv[3]].add(cv[2])
                if not final:
                    bad_exec.append((name, ln, 'EXECUTE WITHOUT RUN: ' + l[:150]))
            if not final: continue
            c = final[0]; cmds[c] += 1
            args = final[1:]
            if c == 'function' and args:
                fn_calls[args[0].replace('darkrpg:', '', 1) if args[0].startswith('darkrpg:') else args[0]] += 1
            elif c == 'schedule' and len(args) >= 2:
                schedules[args[1].replace('darkrpg:', '', 1) if args[1].startswith('darkrpg:') else args[1]] += 1
            elif c == 'scoreboard' and len(args) >= 2:
                if args[0] == 'players':
                    op = args[1]
                    if op in ('set','add','remove','reset','get','enable','display','random'):
                        if op in ('random',) and len(args) >= 5:
                            objs_used[args[3]] += 1; assign_players[args[3]].add(args[2])
                        elif op == 'reset' and len(args) == 3:
                            pass
                        elif len(args) >= 4:
                            tgt, obj = args[2], args[3]
                            objs_used[obj] += 1
                            if op in ('set','add','remove','reset'): assign_players[obj].add(tgt)
                            if op == 'get': check_players[obj].add(tgt)
                    elif op == 'operation' and len(args) >= 7:
                        objs_used[args[3]] += 1; objs_used[args[6]] += 1
                        assign_players[args[3]].add(args[2])
                        check_players[args[6]].add(args[5])
                    elif op == 'display':
                        pass
                    else:
                        bad_exec.append((name, ln, 'scoreboard players? ' + l[:120]))
                elif args[0] == 'objectives' and args[1] == 'add':
                    objs_added[args[2]] += 1
                    if len(args) >= 4: criteria[args[3].split(':',1)[0]] += 1
            elif c == 'tag' and len(args) >= 3 and args[1] in ('add','remove') and args[2].replace('_','').isalnum():
                tags_added[args[2]] += 1
            elif c == 'summon' and args:
                summon_ids[args[0]] += 1
                for m in re.finditer(r'Tags:\[([^\]]*)\]', l):
                    for t in re.findall(r'"([^"]+)"', m.group(1)): tags_added[t] += 1
            elif c == 'give' and len(args) >= 2:
                item_give[args[1]] += 1
            elif c in ('setblock','fill') and args:
                # block id is the first non-coordinate token
                idx = 6 if c == 'fill' else 3
                if len(args) > idx: block_refs[args[idx]] += 1
            elif c in ('tp','teleport'):
                for a in args:
                    for m in re.finditer(r'tag=!?([a-z0-9_]+)', a): tags_used[m.group(1)] += 1
            else:
                for a in args:
                    for m in re.finditer(r'tag=!?([a-z0-9_]+)', a): tags_used[m.group(1)] += 1
    print('=== commands ===')
    print(dict(cmds.most_common()))
    print('=== exec clause kinds ===')
    print(dict(exec_subs.most_common()))
    print('if/unless kinds', dict(exec_kinds))
    print('=== bad exec lines', len(bad_exec))
    for b in bad_exec[:20]: print('  ', b)
    print('=== objectives added ===')
    print(dict(objs_added), 'criteria', dict(criteria))
    print('=== objectives used but not added ===')
    for o in sorted(set(objs_used) - set(objs_added)): print('  ', o, objs_used[o])
    print('=== objectives added but never used ===')
    for o in sorted(set(objs_added) - set(objs_used)): print('  ', o)
    print('=== check-only # players (never assigned) ===')
    for o in sorted(check_players):
        for p in sorted(check_players[o]):
            if p.startswith('#') and p not in assign_players.get(o, set()):
                print('  ', p, o, 'checked', o)
    print('=== tags used but never added (non-builtin) ===')
    for t in sorted(set(tags_used) - set(tags_added)):
        if not t.startswith('darkrpg_'): print('  ', t, tags_used[t])
    print('=== darkrpg tags used but never added ===')
    for t in sorted(set(tags_used) - set(tags_added)):
        if t.startswith('darkrpg_'): print('  ', t, tags_used[t])
    print('=== scheduled', dict(schedules))
    print('=== summon ids', dict(summon_ids))
    print('=== give items', dict(item_give))
    print('=== block refs', dict(block_refs))
    called = set(fn_calls)
    print('=== functions never called (excluding tick/load):', sorted(set(fns) - called - {'tick','load'}))
    print('=== calls to undefined:', sorted(called - set(fns)))
