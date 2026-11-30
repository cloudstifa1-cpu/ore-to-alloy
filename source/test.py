#!/usr/bin/env python3
"""Checks for Ore to Alloy. Run after build.py:  python3 source/test.py
Fails (exit 1) if anything is broken."""
import glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
fails = []

# 1. Every JS file parses (source files and the built service worker)
for f in sorted(glob.glob('source/src/*.js') + glob.glob('source/src/data/*.js')) + ['sw.js']:
    r = subprocess.run(['node', '--check', f], capture_output=True, text=True)
    if r.returncode:
        fails.append('JS error in %s: %s' % (f, r.stderr.strip().splitlines()[-1]))

# 2. The built page has every data file's content in it
html = open('index.html', encoding='utf-8').read()
for f in sorted(glob.glob('source/src/data/*.js')):
    first = next((l.strip() for l in open(f, encoding='utf-8') if len(l.strip()) > 20), None)
    if first and first not in html:
        fails.append('index.html is missing content from %s (run build.py)' % f)

# 3. Every picture the page uses exists
for img in sorted(set(re.findall(r'img/[A-Za-z0-9._-]+\.(?:webp|png|jpg|svg)', html))):
    if not os.path.isfile(img):
        fails.append('missing picture: ' + img)

# 4. Offline copy (sw.js) version matches build.py
ver = re.search(r"VERSION = '([^']+)'", open('source/build.py').read()).group(1)
if ver not in open('sw.js').read():
    fails.append('sw.js version does not match build.py (%s)' % ver)

# 5. Install files exist
for f in ['manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'privacy.html']:
    if not os.path.isfile(f):
        fails.append('missing ' + f)

if fails:
    print('FAILED:\n  ' + '\n  '.join(fails))
    sys.exit(1)
print('all checks passed')
