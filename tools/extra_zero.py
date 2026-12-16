import json,sys
sys.path.insert(0,'tools')
import extra_zero_a as A, extra_zero_b as B
p='content/extra/ca.json'
e=json.load(open(p))
Z=A.Z+B.Z
ids={z['id'] for z in Z}
e['newTopics']=[t for t in e['newTopics'] if t['id'] not in ids]+Z
pr=e.setdefault('prereq',{})
pr.update({'Z1':[],'Z2':['Z1'],'Z3':['Z2'],'Z4':['Z3'],'Z5':['Z4'],'Z6':['Z5'],'Z7':['Z6','Z5']})
# wire the starter path in front of the existing MIPS lessons
pr.update({'U1':['U0','Z1','Z2','Z3'],'U2':['U1','Z4'],'U4':['U2','Z5'],'U5':['U4','Z6'],'U4b':['U1','U4','Z7']})
json.dump(e,open(p,'w'),ensure_ascii=False,indent=1)
print('topics',[t['id'] for t in e['newTopics']])
