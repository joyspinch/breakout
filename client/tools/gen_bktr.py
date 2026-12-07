#!/usr/bin/env python3
"""从 BkMeta/BkLevels/BkArt/BkPlay 的中文数据表生成 client/src/BkTr.zan：
每条数据一个字面量 Tr.T("键", "中文")，让 tools/lang.py extract 能扫到动态数据的键。
数据表改了就重跑：python3 client/tools/gen_bktr.py（在 breakout 根目录）。"""
import re, os
src = 'client/src'
meta = open(os.path.join(src, 'BkMeta.zan'), encoding='utf-8').read()
lv = open(os.path.join(src, 'BkLevels.zan'), encoding='utf-8').read()

def arr(text, name):
    m = re.search(r'string\[\] ' + name + r' = new string\[\] \{(.*?)\};', text, re.S)
    return re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1))

levels = re.findall(r'new BkLevel\("([^"]*)", new string\[\] \{.*?\}, (\d), "([^"]*)"\)', lv)
data = {
    'ach_name': arr(meta, 'achName'), 'ach_desc': arr(meta, 'achDesc'),
    'theme': arr(meta, 'themeName'), 'perk_name': arr(meta, 'perkName'),
    'perk_desc': arr(meta, 'perkDesc'), 'perk_glyph': arr(meta, 'perkGlyph'),
    'gen': arr(lv, 'genNames'),
}
caps_g = ["宽", "分", "慢", "光", "粘", "火", "命", "缩"]
caps_n = ["加宽", "分裂", "缓速", "激光", "黏附", "烈焰", "生命", "缩短"]
boss = ["守门棱镜", "镜像蜂后", "熔核巨像", "终焉棱心"]

def zs(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
def fn(name, keyfmt, items, default='""'):
    out = [f'    public static string {name}(int i) {{']
    for i, s in enumerate(items):
        if s == '':
            continue
        out.append(f'        if (i == {i}) {{ return Tr.T("{keyfmt.format(i)}", {zs(s)}); }}')
    out.append(f'        return {default};')
    out.append('    }')
    return '\n'.join(out)

head = '// 由 client/tools/gen_bktr.py 生成，勿手改：数据表文字的字面量键（供 tools/lang.py extract 扫描）。\nusing System;\nusing Kit;\n\npublic class BkTr {'
parts = []
parts.append(fn('LevelName', 'level.{}.name', [l[0] for l in levels]))
parts.append(fn('LevelTip', 'level.{}.tip', [l[2] for l in levels]))
parts.append(fn('GenName', 'gen.{}.name', data['gen']))
parts.append(fn('BossName', 'boss.{}.name', [''] + boss))
parts.append(fn('AchName', 'ach.{}.name', data['ach_name']))
parts.append(fn('AchDesc', 'ach.{}.desc', data['ach_desc']))
parts.append(fn('ThemeName', 'theme.{}.name', data['theme']))
parts.append(fn('PerkName', 'perk.{}.name', data['perk_name']))
parts.append(fn('PerkDesc', 'perk.{}.desc', data['perk_desc']))
parts.append(fn('PerkGlyph', 'perk.{}.glyph', data['perk_glyph']))
parts.append(fn('CapGlyph', 'cap.{}.glyph', caps_g))
parts.append(fn('CapName', 'cap.{}.name', caps_n))
open(os.path.join(src, 'BkTr.zan'), 'w', encoding='utf-8').write(head + '\n' + '\n\n'.join(parts) + '\n}\n')
print('levels', len(levels), {k: len(v) for k, v in data.items()})
