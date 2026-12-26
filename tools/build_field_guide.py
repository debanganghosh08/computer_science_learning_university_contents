"""Rebuild the field guide's index pages from 08_field_guide/guide_map.txt.

Usage (from the repository root, Python 3.9+, standard library only):
    python tools/build_field_guide.py
"""
import collections
import io
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = os.path.join(ROOT, '08_field_guide')
NAMES = {
    '01_history_and_hardware': ('History and hardware', 'Where computers came from and what the machine is really doing.'),
    '02_programming': ('Programming', 'How code runs, the main languages, and the daily tools of the craft.'),
    '03_cs_core': ('Computer science core', 'The ideas that outlive every framework.'),
    '04_software_engineering': ('Software engineering', 'Designing, building, testing and shipping with other people.'),
    '05_cloud_and_operations': ('Cloud and operations', 'Containers, Kubernetes, infrastructure, monitoring and reliability.'),
    '06_data': ('Data', 'Analysis, statistics, experiments and data engineering.'),
    '07_ai_and_machine_learning': ('AI and machine learning', 'From linear regression to agents, and running them in production.'),
    '08_security': ('Security', 'Defence, professional testing with permission, and the law around both.'),
    '09_specialist_fields': ('Specialist fields', 'Embedded, robotics, graphics, quantum, ledgers, games and payments.'),
}


def read(path):
    with io.open(path, encoding='utf-8') as fh:
        return fh.read()


def write(path, text):
    with io.open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text.rstrip() + '\n')


def summary(path):
    m = re.search(r'^> (.+)$', read(path), re.M)
    return m.group(1).strip().replace('|', '\\|') if m else ''


def main():
    courses = {c['code']: c for c in json.loads(read(os.path.join(ROOT, 'catalog.json')))['courses']}
    sections = collections.OrderedDict()
    for line in read(os.path.join(GUIDE, 'guide_map.txt')).splitlines():
        if line.strip() and not line.startswith('#'):
            folder, slug, title, codes, _ = [p.strip() for p in line.split('|', 4)]
            unknown = [c for c in codes.split() if c not in courses]
            if unknown:
                raise SystemExit(f'{slug}: unknown course {unknown}')
            sections.setdefault(folder, []).append((slug, title, codes.split()))
    done_total, table = 0, []
    for folder, pages in sections.items():
        name, blurb = NAMES[folder]
        rows, done = [], 0
        for slug, title, codes in pages:
            path = os.path.join(GUIDE, folder, slug + '.md')
            links = ' '.join(f"[{c}](../../{courses[c]['path']}/README.md)" for c in codes)
            if os.path.exists(path):
                done += 1
                rows.append(f'| [{title}]({slug}.md) | {summary(path)} | {links} |')
            else:
                rows.append(f'| {title} | Not written yet | {links} |')
        done_total += done
        os.makedirs(os.path.join(GUIDE, folder), exist_ok=True)
        write(os.path.join(GUIDE, folder, 'README.md'), '\n'.join(
            [f'# {name}', '', f'[Field guide](../README.md) · {blurb}', '', '| Page | In one line | Full courses |', '|---|---|---|'] + rows))
        table.append(f'| [{name}]({folder}/README.md) | {done} of {len(pages)} | {blurb} |')
    total = sum(len(p) for p in sections.values())
    path = os.path.join(GUIDE, 'README.md')
    if os.path.exists(path):
        block = '\n'.join(['<!-- index:start -->', '| Section | Pages written | What is in it |', '|---|---|---|'] + table
                          + ['', f'{done_total} of {total} pages written.', '<!-- index:end -->'])
        text, n = re.subn(r'<!-- index:start -->.*?<!-- index:end -->', lambda _: block, read(path), flags=re.S)
        if n != 1:
            raise SystemExit('08_field_guide/README.md needs one index:start / index:end block')
        write(path, text)
    print(f'{done_total} of {total} field guide pages written')


if __name__ == '__main__':
    main()
