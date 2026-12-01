#!/usr/bin/env python3
"""Checks the skill is well formed: front matter, relative links, the tool list, and that no secret was committed. Exit 1 on any problem."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / 'skills' / 'anthropos'
problems = []

text = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
m = re.match(r'---\n(.*?)\n---\n', text, re.S)
if not m: problems.append('SKILL.md has no front matter')
else:
    fm = m.group(1)
    name = re.search(r'^name:\s*(\S+)\s*$', fm, re.M)
    desc = re.search(r'^description:\s*(.+)$', fm, re.M)
    if not name or name.group(1) != SKILL.name: problems.append('front matter name must equal the folder name "%s"' % SKILL.name)
    if not desc: problems.append('front matter has no description')
    elif len(desc.group(1)) > 1024: problems.append('description is longer than 1024 characters (%d)' % len(desc.group(1)))
    elif not re.search(r'\bUse when\b', desc.group(1)): problems.append('description should say when to use the skill ("Use when ...")')

for md in list(SKILL.rglob('*.md')) + [ROOT / 'README.md']:
    for target in re.findall(r'\]\(([^)\s]+)\)', md.read_text(encoding='utf-8')):
        if re.match(r'^(https?:|mailto:|#)', target): continue
        path = (md.parent / target.split('#')[0]).resolve()
        if not path.exists(): problems.append('%s: broken link %s' % (md.relative_to(ROOT), target))

tools = (SKILL / 'references' / 'tools.md').read_text(encoding='utf-8')
n = len(re.findall(r'^### `', tools, re.M))
if n != 27: problems.append('tools.md lists %d tools, expected 27' % n)

SECRETS = [r'npm_[A-Za-z0-9]{30,}', r'gh[pousr]_[A-Za-z0-9]{30,}', r'github_pat_[A-Za-z0-9_]{30,}', r'(?<![0-9a-fA-Fx])0x[0-9a-fA-F]{64}(?![0-9a-fA-F])', r'-----BEGIN [A-Z ]*PRIVATE KEY-----', r'sk-[A-Za-z0-9]{32,}']
for f in ROOT.rglob('*'):
    if f.is_file() and '.git' not in f.parts and f.suffix not in ('.png', '.jpg'):
        body = f.read_text(encoding='utf-8', errors='ignore')
        for pat in SECRETS:
            if f.name == 'validate.py': continue
            if re.search(pat, body): problems.append('%s looks like it contains a secret (%s)' % (f.relative_to(ROOT), pat))

if problems:
    print('\n'.join('FAIL ' + p for p in problems)); sys.exit(1)
print('OK: front matter, %d tools, links, no secrets' % n)
