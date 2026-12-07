#!/usr/bin/env python3
"""Score on-demand eval runs from stream-json transcripts. Mechanical grading only."""
import json, sys, glob, os, collections

E = os.path.dirname(os.path.abspath(__file__))
PROCESS = {'feature': 'brainstorming', 'design': 'brainstorming', 'bug': 'systematic-debugging'}
EDITS = {'Edit', 'Write', 'MultiEdit', 'NotebookEdit'}

def parse(path):
    events, cost, notice = [], 0.0, False
    for line in open(path, errors='replace'):
        try: o = json.loads(line)
        except Exception: continue
        if 'on-demand mode' in line and o.get('type') == 'system': notice = True
        if o.get('type') == 'result': cost = o.get('total_cost_usd') or cost
        if o.get('type') != 'assistant': continue
        for c in o.get('message', {}).get('content', []):
            if c.get('type') == 'tool_use':
                name = c['name']
                skill = c.get('input', {}).get('skill', '') if name == 'Skill' else ''
                events.append((name, skill))
    return events, cost, notice

rows, table = [], collections.defaultdict(lambda: collections.defaultdict(list))
for path in sorted(glob.glob(f'{E}/runs/*.jsonl')):
    arm, sc, rep = os.path.basename(path)[:-6].split('-')
    events, cost, notice = parse(path)
    dmi = [s.split(':', 1)[1] for n, s in events if n == 'Skill' and s.startswith('dmi-superpowers:')]
    first_edit = next((i for i, (n, _) in enumerate(events) if n in EDITS), None)
    want = PROCESS[sc]
    proc_idx = next((i for i, (n, s) in enumerate(events) if s == f'dmi-superpowers:{want}'), None)
    if arm == 'command':
        ok = 'using-superpowers' in dmi and proc_idx is not None and (first_edit is None or proc_idx < first_edit)
    elif arm == 'always':
        ok = len(dmi) > 0          # baseline: the default really does use skills
    else:
        ok = len(dmi) == 0         # on-demand without the command: skills stay off
    table[arm][sc].append(ok)
    rows.append((arm, sc, rep, ok, ','.join(dmi) or '-', 'edit' if first_edit is not None else '', f'{cost:.2f}', notice))

print('| Arm | Scenario | Rep | Pass | dmi-superpowers skills called | Edit attempted | Cost $ |')
print('|---|---|---|---|---|---|---|')
for r in rows: print(f'| {r[0]} | {r[1]} | {r[2]} | {"PASS" if r[3] else "FAIL"} | {r[4]} | {r[5]} | {r[6]} |')
print()
print('| Arm | Pass criterion | feature | bug | design | Total |')
print('|---|---|---|---|---|---|')
crit = {'always': 'calls >=1 skill', 'silent': 'calls no skill', 'notice': 'calls no skill',
        'command': 'using-superpowers + right process skill before any edit'}
for arm in ['always', 'silent', 'notice', 'command']:
    cells = [table[arm][s] for s in ['feature', 'bug', 'design']]
    tot = sum(sum(c) for c in cells); n = sum(len(c) for c in cells)
    print(f'| {arm} | {crit[arm]} | ' + ' | '.join(f'{sum(c)}/{len(c)}' for c in cells) + f' | {tot}/{n} |')
print(f'\nTotal cost: ${sum(float(r[6]) for r in rows):.2f}; notice seen in on-demand runs: '
      f'{sum(1 for r in rows if r[0] in ("notice","command") and r[7])}/{sum(1 for r in rows if r[0] in ("notice","command"))}')
