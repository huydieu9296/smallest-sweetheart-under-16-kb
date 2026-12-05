import json,os,re
F=re.compile(r'\w+').findall
S='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
N=lambda s:[x for x in F(s)if x!='I'and x[0].isupper()]
i=os.listdir('/input')[0]
n,q,h,s=json.load(open('/input/'+i)).values()
w={x.lower()for x in F(s)if len(x)>2}
r=sorted({x for t in h if t[:6]=='user: 'and{y.lower()for y in F(t[6:])}&w for x in N(t[6:])})
p=f"{n}, {S[S.index(q)+1]}!"
if r:p+=' '+', '.join(r)
if len(p)<350:p+=' '+('Hi.','Yo.','Hm.')[len(s)%3]
m=N(s)[:10]
os.makedirs('/output',511,1)
open('/output/'+i[:-2]+'out','w').write(json.dumps({'reply':p,'remember':m}))
