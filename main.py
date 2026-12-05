import json,os,re
F=re.compile(r'\w+').findall
S='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
def N(s):return[x for x in F(s)if x!='I'and x[0].isupper()]
i=os.listdir('/input')[0]
n,q,h,s=json.load(open('/input/'+i)).values()
w={x.lower()for x in F(s)if len(x)>2}
r=[*dict.fromkeys(x for t in h if t[:6]=='user: 'and{y.lower()for y in F(t[6:])}&w for x in N(t[6:]))]
p=f"{n}, {S[S.index(q)+1]}!"
if r:p+=' I remember '+', '.join(r)+'.'
if len(p)<350:p+=' '+('Hi.','Yo.','Hm.')[(len(h)+len(s))%3]
m=[]
for x in N(s):
 if m and len(m[-1]+x)<100:m[-1]+=' '+x
 elif len(m)<10:m+=[x]
os.makedirs('/output',511,1)
open('/output/'+i[:-2]+'out','w').write(json.dumps({'reply':p,'remember':m})+'\n')
