import json,os,re
F=re.compile(r'\w+').findall
W=' vent yay    hug   nap safe hype  alone game'.split(' ')
N=lambda s:[x for x in F(s)if x[0].isupper()]
i=os.listdir('/input')[0]
n,q,h,s=json.load(open('/input/'+i)).values()
w={x.lower()for x in F(s)if x[2:]}
r=sorted({x for t in h if t[0]=='u'for x in N(t[6:])if w&{y.lower()for y in F(t[6:])}})
p=f"{n}, {W[sum(q.encode())%17]}!a "
if r:p+=', '.join(r)
m=N(s)[:10]
os.makedirs('/output',511,1)
json.dump({'reply':p,'remember':m},open('/output/'+i[:-2]+'out','w'))
