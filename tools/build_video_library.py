"""Rebuild 07_library/video_library/ from the open HackerTube dataset.

Usage (from the repository root, Python 3.9+, standard library only):
    python tools/build_video_library.py PATH_TO_DATA_FOLDER

PATH_TO_DATA_FOLDER holds `videos.jsonl` and `taxonomy.json` from the HackerTube
export (https://hackertube.org/data, ODC-By 1.0). The dataset itself is not stored here.

What it writes:
    README.md            how to use the library, the 100 to start with, credits
    topics/<area>/*.md   every computing video, one page per topic
    by_course/<group>.md a watch list for each course, matched with course_map.txt
    coverage.md          how many videos each course got, and which courses have none
"""
import collections
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '07_library', 'video_library')
PER_COURSE = 12
THIN = 4

# Whole areas that belong to computing, plus single topics from the other areas.
AREAS = ['computing-history-culture', 'hardware', 'math-theory', 'software', 'systems-security', 'ai-data']
EXTRA = {
    'design-graphics-media': ['computer-graphics-rendering', 'ux-ui-design', 'creative-coding-generative-art',
                              'vr-ar-spatial', 'graphic-design-typography', 'product-industrial-design', 'animation-vfx'],
    'games': ['game-programming-engines', 'game-design', 'indie-game-development'],
    'business-economics': ['startups-entrepreneurship', 'product-growth-marketing', 'management-leadership',
                           'tech-industry-business'],
    'ideas-education': ['university-lectures', 'education-learning', 'science-method-communication',
                        'productivity-self-improvement'],
    'physics-space': ['quantum-physics'],
}
LEVELS = {'intro': 'beginner', 'general': 'any level', 'intermediate': 'intermediate', 'advanced': 'advanced'}
CREDIT = ('Video list and descriptions: [HackerTube](https://hackertube.org), derived from '
          '[open-index/hacker-news](https://huggingface.co/datasets/open-index/hacker-news), both under '
          '[ODC-By 1.0](https://opendatacommons.org/licenses/by/1-0/). The videos belong to their creators.')


def read(path):
    with io.open(path, encoding='utf-8') as fh:
        return fh.read()


def write(rel, lines):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(lines).rstrip() + '\n')


def clean(text):
    text = re.sub(r'\s+', ' ', text or '').strip()
    return re.sub(r'([\[\]|<>*_`])', r'\\\1', text)


def norm(title):
    return re.sub(r'[^a-z0-9]+', ' ', title.lower()).strip()


def entry(v, why=True):
    note = f" _Why it is recommended:_ {clean(v['why_hn'])}" if why and v.get('why_hn') else ''
    old = ' · dated, watch for the ideas' if v['shelf_life'] == 'dated' else ''
    return (f"- **[{clean(v['title'])}]({v['url']})** · {clean(v['channel'])} · {LEVELS.get(v['level'], v['level'])}"
            f"{old}. {clean(v['summary'])}{note}")


def load_videos(folder):
    kept, titles, dropped = [], set(), collections.Counter()
    for line in read(os.path.join(folder, 'videos.jsonl')).splitlines():
        v = json.loads(line)
        cats = {c['id'] for c in v['categories']}
        areas = {c['area'] for c in v['categories']}
        if not (areas & set(AREAS) or any(cats & set(EXTRA.get(a, [])) for a in areas)):
            dropped['outside computing'] += 1
        elif v['shelf_life'] == 'news':
            dropped['tied to one news event'] += 1
        elif norm(v['title']) in titles and len(norm(v['title'])) > 12:
            dropped['second upload of the same talk'] += 1
        else:
            titles.add(norm(v['title']))
            v['cats'] = cats
            v['recommended'] = v['hn']['recommenders'] > 0
            kept.append(v)
    return kept, dropped


def pattern(word):
    # Words of five letters or fewer match whole words only ("worm" is not "wormhole"); longer ones match word starts.
    end = r'(?:s|es)?(?![a-z0-9])' if len(word) <= 5 else ''
    return re.compile(r'(?<![a-z0-9])' + re.escape(word) + end)


def load_map():
    rows = {}
    for line in read(os.path.join(OUT, 'course_map.txt')).splitlines():
        if line.strip() and not line.startswith('#'):
            code, cats, words = [p.strip() for p in line.split('|')]
            rows[code] = (set(cats.split()), [pattern(w.strip().lower()) for w in words.split(';') if w.strip()])
    return rows


def match(videos, cats, pats):
    hits = []
    for v in videos:
        if not v['recommended'] or not (v['cats'] & cats):
            continue
        points = 0
        for p in pats:
            points += 4 * bool(p.search(v['_title'])) + 3 * bool(p.search(v['_tags'])) + bool(p.search(v['_text']))
        if points >= 3:
            hits.append((points + min(v['score'], 25) / 4 + 2 * (len(v['cats'] & cats) - 1), v))
    hits.sort(key=lambda h: (-h[0], h[1]['title']))
    return [v for _, v in hits[:PER_COURSE]]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = sys.argv[1]
    catalog = json.loads(read(os.path.join(ROOT, 'catalog.json')))
    taxonomy = json.loads(read(os.path.join(folder, 'taxonomy.json')))
    videos, dropped = load_videos(folder)
    for v in videos:
        v['_title'] = v['title'].lower()
        v['_tags'] = ' ; '.join(v['tags'] + [v['primary_topic']]).lower()
        v['_text'] = v['summary'].lower()

    # topic pages
    topic_rows = []
    for area in taxonomy['areas']:
        wanted = [c for c in area['categories'] if area['id'] in AREAS or c['id'] in EXTRA.get(area['id'], [])]
        if not wanted:
            continue
        folder_name = area['id'].replace('-', '_')
        links = []
        for c in wanted:
            rows = [v for v in videos if c['id'] in v['cats']]
            if not rows:
                continue
            rec = [v for v in rows if v['recommended']]
            cited = [v for v in rows if not v['recommended']]
            lines = [f"# Videos: {c['name']}", '', f"[Video library](../../README.md) · {area['name']}", '',
                     f'{len(rec)} recommended videos, strongest first.', ''] + [entry(v) for v in rec]
            if cited:
                lines += ['', '## Discussed, but not clearly recommended', '']
                lines += [entry(v, why=False) for v in cited]
            page = c['id'].replace('-', '_')
            write(f'topics/{folder_name}/{page}.md', lines + ['', '---', '', CREDIT])
            links.append(f"[{c['name']}](topics/{folder_name}/{page}.md) ({len(rows)})")
        count = len({v['vid'] for v in videos if any(c['id'] in v['cats'] for c in wanted)})
        topic_rows.append(f"| {area['name']} | {count} | {' · '.join(links)} |")

    # course pages
    rules = load_map()
    missing = [c['code'] for c in catalog['courses'] if c['code'] not in rules]
    if missing:
        sys.exit('course_map.txt has no line for: ' + ', '.join(missing))
    major_name = {m['code']: m.get('title') or m.get('name') for m in catalog['majors']}
    groups, coverage, used = collections.OrderedDict(), [], set()
    for c in catalog['courses']:
        prefix = re.match(r'[A-Z]+', c['code']).group()
        if c['year'] == 1 and not c['major']:
            key, title = 'year_1', 'Year 1'
        elif c['year'] == 2 and not c['major']:
            key, title = 'year_2', 'Year 2'
        elif prefix == 'OV':
            key, title = 'overlaps', 'Overlap specializations'
        elif prefix in major_name:
            key, title = prefix.lower(), major_name[prefix]
        else:
            key, title = 'shared_years_3_to_5', 'Shared courses, Years 3 to 5'
        found = match(videos, *rules[c['code']])
        used |= {v['vid'] for v in found}
        coverage.append((c, found, key))
        groups.setdefault(key, (title, []))[1].append((c, found))
    group_rows = []
    for key, (title, rows) in groups.items():
        lines = [f'# Watch list: {title}', '', '[Video library](../README.md)', '',
                 'Watch these beside the course, not instead of it. Try the exercise first, then watch, then explain the idea '
                 'in your own words without the video.', '']
        for c, found in rows:
            lines += [f"## [{c['code']}](../../../{c['path']}/README.md) · {c['title']}", '']
            lines += [entry(v) for v in found] or ['No good match in the collection. Use the resources in the course page.']
            lines.append('')
        write(f'by_course/{key}.md', lines + ['---', '', CREDIT])
        group_rows.append(f"| [{title}](by_course/{key}.md) | {len(rows)} | {sum(len(f) for _, f in rows)} |")

    none = [c for c, f, _ in coverage if not f]
    thin = [c for c, f, _ in coverage if 0 < len(f) < THIN]
    write('coverage.md', [
        '# Coverage: videos per course', '', '[Video library](README.md)', '',
        f'{len(coverage)} courses: {len(coverage) - len(none) - len(thin)} have {THIN} or more matched videos, '
        f'{len(thin)} have 1 to {THIN - 1}, and {len(none)} have none. The list is capped at {PER_COURSE} per course.', '',
        'The collection comes from years of developer discussion, so it is deep on programming, systems, security, mathematics '
        'and computing history, and thin on current operations tools. For thin courses, use the written resources on the course page.', '',
        '| Course | Title | Videos |', '|---|---|---|']
        + [f"| [{c['code']}](by_course/{k}.md) | {c['title']} | {len(f)} |" for c, f, k in coverage])

    core = [v for v in videos if v['recommended'] and v['shelf_life'] == 'evergreen'
            and any(k['area'] in ('hardware', 'math-theory', 'software', 'systems-security', 'ai-data') for k in v['categories'])]
    core.sort(key=lambda v: (-v['score'], v['title']))
    write('README.md', [
        '# Video library', '',
        f'{len(videos):,} talks, lectures and demos about computing that developers have kept recommending to each other since 2007, '
        'sorted by topic and matched to the courses in this university.', '',
        '## How to use it', '',
        '1. **Taking a course?** Open its watch list below and pick one or two videos, not all of them.',
        '2. **Exploring a field?** Open a topic page and start at the top; the strongest are first.',
        '3. **Watch actively.** Write three things you expect before you start, pause to predict the next step, and afterwards '
        'build or explain one idea from memory.',
        '4. **Check the date.** Tools in older talks have changed. The ideas are usually why the talk is still recommended.', '',
        '## Watch lists by course', '', '| Group | Courses | Matched videos |', '|---|---|---|'] + group_rows + [
        '', 'See [coverage](coverage.md) for the count per course and the courses with no match.', '',
        '## Browse by topic', '', '| Area | Videos | Topics |', '|---|---|---|'] + topic_rows + [
        '', '## 100 to start with', '',
        'The most consistently recommended computing videos that have not gone out of date.', '']
        + [f"{i}. [{clean(v['title'])}]({v['url']}) · {clean(v['channel'])} · {LEVELS.get(v['level'], v['level'])}"
           for i, v in enumerate(core[:100], 1)] + [
        '', '## What was left out', '',
        'The source collection has {:,} videos. Left out: {}.'.format(
            len(videos) + sum(dropped.values()), ', '.join(f'{n:,} {k}' for k, n in dropped.most_common())), '',
        '## Sources and credit', '', CREDIT, '',
        'Descriptions were machine-labelled in the source and a few percent may be wrong, so treat them as a guide to what to '
        'watch and not as facts to cite. To rebuild these pages: `python tools/build_video_library.py DATA_FOLDER`.'])
    print(f'{len(videos)} videos kept, {dict(dropped)}; {len(used)} matched to courses; '
          f'{len(none)} courses with none {[c["code"] for c in none]}; {len(thin)} thin {[c["code"] for c in thin]}')


if __name__ == '__main__':
    main()
