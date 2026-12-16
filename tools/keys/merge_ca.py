import json,sys
sys.path.insert(0,'tools/keys')
K={}
for m in ['ca1','ca2','ca3','ca4']: K.update(__import__(m).K)
M=__import__('ca4').M
p='content/extra/ca.json'; e=json.load(open(p))
c=json.load(open('content/ca.json'))
newids={t['id'] for t in e['newTopics']}
for t in e['newTopics']:
    for i,q in enumerate(t.get('exercises') or []): q['key']=K[f"{t['id']}#{i}"]
for t in c['topics']:
    ks={str(i):K[f"{t['id']}#{i}"] for i,_ in enumerate(e['topics'][t['id']]['exercises'] if 'exercises' in e['topics'].get(t['id'],{}) else (t.get('exercises') or []))}
    if ks: e['topics'].setdefault(t['id'],{})['keys']=ks
e['mockKeys']={m['id']:{str(i):M[f"{m['id']}#{i}"] for i,_ in enumerate(m['questions'])} for m in c['mocks']}
json.dump(e,open(p,'w'),ensure_ascii=False,indent=1)
print('ok', len(K), len(M))
