import json,os,re,sys
F=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
def N(s):return[x for x in F(s)if x!='I'and x[0].isupper()]
try:
 i=[x for x in os.listdir('/input')if x.endswith('.in')][0]
 d=json.load(open('/input/'+i));o='/output/'+i[:-3]+'.out'
except Exception:
 d=json.load(sys.stdin);o=None
n=d['name'];h=d['history'];s=d['message']
w={x.lower()for x in F(s)if len(x)>2}
u=[x[6:]for x in h if x[:6]=='user: ']
r=[]
for t in u:
 if any(len(x)>2 and x.lower()in w for x in F(t)):
  for x in N(t):
   if x not in r:r.append(x)
p=('Oh'if len(h)%2==0 else'Hey')+f" {n}, {M[d['mood']]}!"
if r:p+=' I remember '+(', '.join(r[:-1])+' and '+r[-1]if len(r)>1 else r[0])+'.'
if len(p)<350:p+=(' '+"I'm here for you."if(len(h)+len(s))%3==0 else" Tell me more."if(len(h)+len(s))%3==1 else" I'm listening.")
m=[]
for x in N(s):
 if m and len(m[-1])+1+len(x)<101:m[-1]+=' '+x
 elif len(m)<10:m.append(x)
a=json.dumps({'reply':p,'remember':m})+'\n'
if o:
 os.makedirs('/output',exist_ok=True);open(o,'w').write(a)
else:sys.stdout.write(a)
