import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[x for x in W(s)if x[0].isupper()]
i=os.listdir('/input')[0]
n,o,H,g=json.load(open('/input/'+i)).values()
m={x.lower()for x in W(g)if x[2:]}
R=[y for h in H if h[0]=='u'and any(x.lower()in m for x in W(h[6:]))for y in N(h[6:])]
t='hy yay s hug td nap ao safe ay vent et hype ll alone bd game'.split()
p=f"{n} {t[t.index(o[::4])+1]} x {' '.join(R)}"
json.dump({'reply':p,'remember':N(g)},open(f'/output/{i[:-2]}out','w'))
