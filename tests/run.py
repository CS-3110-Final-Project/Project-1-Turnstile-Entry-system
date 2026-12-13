import json, sys, csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'src'))
from turnstile import Turnstile, TRANSITIONS, STATES, INPUTS
model=json.loads((ROOT/'model'/'dfa.json').read_text())
assert set(TRANSITIONS)==set(STATES)
assert all(set(TRANSITIONS[q])==set(INPUTS) for q in STATES)
assert all(TRANSITIONS[q][a] in STATES for q in STATES for a in INPUTS)
assert TRANSITIONS==model['transitions']
cases=json.loads((ROOT/'tests'/'cases.json').read_text())
rows=[]
for case in cases:
    machine=Turnstile()
    for event in case['events']: machine.handle(event)
    actual=machine.state
    passed=actual==case['expected']
    rows.append([case['id'],' '.join(case['events']) or '(empty)',case['expected'],actual,'PASS' if passed else 'FAIL',case['purpose']])
with (ROOT/'results'/'test_results.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['id','input','expected','actual','pass','what_it_tests']);w.writerows(rows)
for row in rows:print(f'{row[0]:>2} {row[4]:<4} {row[2]:<19} {row[3]:<19} {row[1]}')
print('PASS',sum(r[4]=='PASS' for r in rows),'/',len(rows))
if any(r[4]!='PASS' for r in rows):sys.exit(1)
