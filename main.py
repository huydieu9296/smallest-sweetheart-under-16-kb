import json,os,re
F=re.compile(r'\w+').findall
W=' vent yay    heart   rest safe hype  friend quest'.split(' ')
N=lambda s:[x for x in F(s)if x[0].isupper()]
i=os.listdir('/input')[0]
n,q,h,s=json.load(open('/input/'+i)).values()
w={x.lower()for x in F(s)if x[2:]}
r=sorted({x for t in h if t[0]>'c'for x in N(t[6:])if w&{y.lower()for y in F(t[6:])}})
json.dump({'reply':n+','+W[sum(q.encode())%17]+',i,'+','.join(r),'remember':N(s)[:10]},open('/output/'+i[:-2]+'out','w'))