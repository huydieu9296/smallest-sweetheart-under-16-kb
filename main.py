import json,os,re
F=re.compile(r'\w+').findall
S='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
def N(s):return[x for x in F(s)if x!='I'and x[0].isupper()]
i=os.listdir('/input')[0]
n,q,h,s=json.load(open('/input/'+i)).values()
w={x.lower()for x in F(s)if len(x)>2}
r=[]
for t in[x[6:]for x in h if x[:6]=='user: ']:
 if any(x.lower()in w for x in F(t)):
  for x in N(t):x in r or r.append(x)
p=('Oh','Hey')[len(h)&1]+f" {n}, {S[S.index(q)+1]}!"
if r:p+=' I remember '+' and '.join(', '.join(r).rsplit(', ',1))+'.'
if len(p)<350:p+=' '+("I'm here.",'Tell me more.',"I'm listening.")[(len(h)+len(s))%3]
m=[]
for x in N(s):
 if m and len(m[-1])+len(x)<100:m[-1]+=' '+x
 elif len(m)<10:m+=[x]
os.makedirs('/output',0o777,1)
open('/output/'+i[:-3]+'.out','w').write(json.dumps(dict(reply=p,remember=m))+'\n')
