"""One-off catalog QA pass (October 2026): bring catalog.json's prerequisites in line with what the course writers
recommended (their READMEs already state these). Adds two optional fields that tools/build_indexes.py renders:
`recommended` (helpful, not required) and `one_of` (list of alternatives, any one satisfies).
Validates: every code exists; a prerequisite is taught in an EARLIER semester; a co-requisite in the same or an earlier
semester. Run: python tools/apply_catalog_qa.py  (idempotent)."""
import json, sys

CAT = 'catalog.json'
c = json.load(open(CAT, encoding='utf8'))
by = {x['code']: x for x in c['courses']}

PRE = {  # course: prerequisites to ADD
    'BE305': ['CS213'], 'OPS301': ['CS213'], 'CLD301': ['CS213'],
    'CSG304': ['FND113'], 'DLR301': ['FND113'], 'CAR301': ['FND112', 'FND106'], 'FE301': ['FND111'], 'BE301': ['FND114', 'FND115'],
    'CS205': ['FND105', 'FND106'],
    'AIE304': ['AIE301'], 'AIE305': ['AIE301'],
    'CLD404': ['CLD303'], 'CLD401': ['CLD302'],
    'BE401': ['BE305'], 'BE404': ['BE305'],
    'MLE401': ['MLE303'], 'MLE402': ['CS214'],
    'SWE401': ['CS211', 'CS212'], 'SWE501': ['SWE402'],
    'DLR401': ['DLR303', 'DLR304'], 'DLR402': ['DLR303'], 'DLR403': ['DLR301'], 'DLR404': ['CS202'],
    'DSC303': ['FND115'], 'DSC304': ['DSC301'], 'DSC501': ['DSC301', 'DSC304'], 'DSC403': ['DSC305'], 'DSC404': ['DSC305'],
    'DAN304': ['DAN301'], 'DAN403': ['DAN305'],
    'FE401': ['FE302', 'FE304'], 'FE403': ['FE301', 'FE302'], 'FE404': ['FE302', 'FE303', 'FE401'], 'FE402': ['FE304'],
    'SEC403': ['SEC304', 'CS202'], 'SEC404': ['SEC302'], 'SEC402': ['SEC304'], 'SEC501': ['SEC402'],
    'OPS304': ['OPS303'], 'OPS402': ['CS212'],
    'SAR403': ['SAR302', 'SAR303'], 'SAR404': ['SAR301', 'SAR304'], 'SAR402': ['SAR302', 'SAR303'],
    'FDE404': ['FDE401', 'FDE402'], 'FDE402': ['FDE303'],
    'MOB403': ['MOB304', 'MOB305'],
    'EMB404': ['EMB301', 'EMB303'], 'EMB403': ['EMB302', 'EMB305'], 'EMB401': ['CS214'],
}
CO = {'FDE304': ['AIE305'], 'EMB302': ['EMB301']}
REC = {
    'SWE304': ['CS216'], 'AIE304': ['CS216'], 'BE404': ['CLD303'], 'SWE401': ['SWE305'], 'SWE403': ['SWE305'],
    'FE401': ['FE305'], 'SEC404': ['CS214'],
}
ONE_OF = {'MOB401': [['MOB301', 'MOB302']], 'MOB402': [['MOB301', 'MOB302']]}
DROP = {'MOB401': ['MOB301'], 'MOB402': ['MOB301', 'MOB302']}  # replaced by the one-of rule above

sem = lambda code: by[code]['semester']
errors, changed = [], 0


def add(course, field, codes):
    global changed
    if course not in by:
        errors.append(f'unknown course {course}'); return
    lst = by[course].setdefault(field, [])
    for k in codes:
        if k not in by:
            errors.append(f'{course}.{field}: unknown {k}'); continue
        if k == course or k in lst:
            continue
        lst.append(k); changed += 1


for course, codes in DROP.items():
    by[course]['prerequisites'] = [p for p in by[course]['prerequisites'] if p not in codes]
for course, codes in PRE.items():
    add(course, 'prerequisites', codes)
for course, codes in CO.items():
    add(course, 'corequisites', codes)
    by[course]['prerequisites'] = [p for p in by[course]['prerequisites'] if p not in codes]
for course, codes in REC.items():
    add(course, 'recommended', [k for k in codes if k not in by[course]['prerequisites']])
for course, groups in ONE_OF.items():
    by[course]['one_of'] = groups

# same-semester "prerequisites" become co-requisites (RES501 runs alongside RES502 / THS501, all S9)
for code in ('RES502', 'THS501'):
    if 'RES501' in by[code]['prerequisites']:
        by[code]['prerequisites'].remove('RES501'); add(code, 'corequisites', ['RES501'])
# a co-requisite taught in a LATER semester is really "recommended" (take it alongside or after)
for x in c['courses']:
    later = [p for p in x.get('corequisites', []) if p in by and sem(p) > x['semester']]
    if later:
        x['corequisites'] = [p for p in x['corequisites'] if p not in later]
        add(x['code'], 'recommended', later)

# validate every course (not only the changed ones)
for x in c['courses']:
    for p in x.get('prerequisites', []):
        if p not in by:
            errors.append(f"{x['code']}: unknown prerequisite {p}")
        elif sem(p) >= x['semester']:
            errors.append(f"{x['code']} (S{x['semester']}): prerequisite {p} is taught in S{sem(p)}")
    for p in x.get('corequisites', []):
        if p in by and sem(p) > x['semester']:
            errors.append(f"{x['code']} (S{x['semester']}): co-requisite {p} is taught later, in S{sem(p)}")
    for g in x.get('one_of', []):
        for p in g:
            if p not in by or sem(p) >= x['semester']:
                errors.append(f"{x['code']}: one-of option {p} missing or not earlier")

print(f'{changed} additions')
if errors:
    print('PROBLEMS:'); [print(' ', e) for e in errors]
if '--write' in sys.argv:
    with open(CAT, 'w', encoding='utf8', newline='\n') as fh:  # the repo's format: 1-space indent, LF, trailing newline
        json.dump(c, fh, ensure_ascii=False, indent=1)
        fh.write('\n')
    print('catalog.json written')
