#!/usr/bin/env python3
"""lang/src/<code>.tsv（键\t译文）→ lang/<code>.json。译文里的换行写作 \n。"""
import json, sys, glob, os
base = json.load(open('lang/zh-Hans.json', encoding='utf-8'))
for p in sorted(glob.glob('lang/src/*.tsv')):
    code = os.path.basename(p)[:-4]
    d = {}
    for ln in open(p, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln or '\t' not in ln:
            continue
        k, v = ln.split('\t', 1)
        d[k] = v.replace('\\n', '\n')
    miss = [k for k in base if k not in d]
    extra = [k for k in d if k not in base]
    json.dump(dict(sorted(d.items())), open(f'lang/{code}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{code}: {len(d)} keys, missing {len(miss)} {miss[:5]}, extra {len(extra)} {extra[:5]}')
