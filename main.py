import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s) if w[0].isupper() and w!='I']
f=[x for x in os.listdir('/input') if x.endswith('.in')][0]
c=json.load(open('/input/'+f))
u=[h[6:] for h in c['history'] if h.startswith('user: ')]
p=[h[11:] for h in c['history'] if h.startswith('companion: ')]
mw={w.lower() for w in W(c['message']) if len(w)>=3}
r=[]
for l in u:
 if any(len(w)>=3 and w.lower() in mw for w in W(l)):
  for n in N(l):
   if n not in r:r.append(n)
s='Oh '+c['name']+', '+M[c['mood']]+'!'
if r:s+=' I remember '+(', '.join(r[:-1])+' and ' if len(r)>1 else '')+r[-1]+'.'
else:s+=' Tell me more.'
if p and [w.lower() for w in W(s)]==[w.lower() for w in W(p[-1])]:s+=' Again.'
m=[]
for n in N(c['message']):
 if n not in m:m.append(n)
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':m[:10]},ensure_ascii=False)+'\n')
