"""Check course chapter notes: every lesson in the syllabus is taught, and every printed result is real.

Usage (from the repository root, Python 3.9+):
    python tools/check_chapters.py [chapter.md or folder ...]
"""
import concurrent.futures as cf
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_field_guide import BANNED, BLOCK, ROOT, read, run, samples, tidy  # noqa: E402

PARTS = ['**You will learn:**', '**Common mistakes:**', '**Try it:**', '**AI pair exercise:**']


def syllabus_lessons(course, number):
    text = read(os.path.join(course, 'README.md'))
    m = re.search(rf'^### Chapter {number}\b.*?(?=^### |^## |\Z)', text, re.S | re.M)
    return re.findall(rf'^\|\s*({number}\.\d+)\b', m.group(), re.M) if m else []


def check(path):
    text, bad, ran = read(path), [], 0
    prose = BLOCK.sub('', text)
    number = int(re.match(r'\d+', os.path.basename(path)).group())
    course = os.path.dirname(os.path.dirname(path))
    if not re.match(rf'# [A-Z]+\d+[A-Z]? · Chapter {number} · ', text):
        bad.append('title line does not follow the template')
    if not all(k in text[:900] for k in ('**Goal:**', '**Time:**', '**Level:**')):
        bad.append('Goal, Time or Level is missing at the top')
    wanted = syllabus_lessons(course, number)
    parts = re.split(r'^## ', prose, flags=re.M)
    lessons = {m.group(1): p for p in parts for m in [re.match(r'Lesson (\d+\.\d+)\b', p)] if m}
    if not wanted:
        bad.append('no lessons found for this chapter in the syllabus')
    for w in wanted:
        if w not in lessons:
            bad.append(f'lesson {w} is missing')
        else:
            gone = [p for p in PARTS if p not in lessons[w]]
            if gone:
                bad.append(f'lesson {w} lacks ' + ', '.join(gone))
    words = len(re.findall(r'\w+', prose))
    if words < 2000:
        bad.append(f'only {words} words of prose')
    quiz = text.split('## Chapter quiz')[-1] if '## Chapter quiz' in text else ''
    if quiz.count('<details>') < 5 or text.count('<details>') != text.count('</details>'):
        bad.append('the quiz needs at least 5 closed <details> answers')
    if '## Further reading' not in text or not re.search(r'_Last reviewed: 20\d\d-\d\d_\s*$', text):
        bad.append('Further reading or the review line is missing')
    if any(not m.group(1).strip() for m in BLOCK.finditer(text)):
        bad.append('a code block has no language')
    if BANNED.search(prose):
        bad.append('banned phrase: ' + BANNED.search(prose).group())
    for lang, code, expected in samples(text):
        try:
            got = run(lang, code)
        except subprocess.TimeoutExpired:
            got = '[timed out]'
        except Exception as e:                                     # a broken sample is a finding, not a crash
            got = f'[{type(e).__name__}: {e}]'
        if got is None:
            continue
        if tidy(got) != tidy(expected):
            bad.append(f'{lang} sample prints something else.\n--- page\n{tidy(expected)[:600]}\n--- actual\n{tidy(got)[:800]}')
        else:
            ran += 1
    return path, words, ran, bad


def main():
    pages = []
    for t in [os.path.abspath(a) for a in sys.argv[1:]] or [ROOT]:
        if os.path.isdir(t):
            pages += [os.path.join(d, f) for d, _, fs in os.walk(t) if os.path.basename(d) == 'chapters'
                      for f in fs if re.match(r'\d+_.*\.md$', f)]
        else:
            pages.append(t)
    failed = 0
    with cf.ThreadPoolExecutor(4) as pool:
        for path, words, ran, bad in pool.map(check, sorted(pages)):
            failed += bool(bad)
            print(f"{'FAIL' if bad else 'ok  '} {os.path.relpath(path, ROOT)}: {words} words, {ran} samples checked")
            for b in bad:
                print('     - ' + b)
    print(f'{len(pages)} chapters, {failed} failed')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
