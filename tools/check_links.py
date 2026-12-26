"""Check every relative link in the repository's Markdown files.

Usage (from the repository root, Python 3.9+, standard library only):
    python tools/check_links.py [folder ...]
"""
import io
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK = re.compile(r'\[(?:[^\[\]\\]|\\.)*\]\(<?([^()\s<>]+(?:\([^()\s]*\)[^()\s<>]*)*)>?(?:\s+"[^"]*")?\)')
FENCE = re.compile(r'^(```|~~~).*?^\1\s*$', re.S | re.M)


def main():
    starts = [os.path.abspath(a) for a in sys.argv[1:]] or [ROOT]
    bad = files = links = 0
    for start in starts:
        for folder, dirs, names in os.walk(start):
            dirs[:] = [d for d in dirs if d != '.git']
            for name in names:
                if not name.endswith('.md'):
                    continue
                files += 1
                path = os.path.join(folder, name)
                with io.open(path, encoding='utf-8') as fh:
                    text = FENCE.sub('', fh.read())
                text = re.sub(r'`[^`\n]*`', '', text)
                for target in LINK.findall(text):
                    if re.match(r'[a-z][a-z0-9+.-]*:|#', target, re.I):
                        continue
                    links += 1
                    rel = urllib.parse.unquote(target.split('#')[0].split('?')[0])
                    if not os.path.exists(os.path.normpath(os.path.join(folder, rel))):
                        bad += 1
                        print(f'{os.path.relpath(path, ROOT)}: {target}')
    print(f'{files} files, {links} relative links, {bad} broken')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
