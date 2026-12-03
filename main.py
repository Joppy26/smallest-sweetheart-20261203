import json,os,re
F=lambda t:re.findall(r'\w+',t)
f='/input/'+os.listdir('/input')[0]
n,m,h,s=json.load(open(f)).values()
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
S={x for x in F(s.lower())if len(x)>2}
def A(t):return[w for w in F(t)if w[0].isupper()and w!='I']
R=[]
for l in h:
 if l[:6]=='user: 'and S&{x for x in F(l[6:].lower())if len(x)>2}:R+=A(l[6:])
r=f'Oh {n}, {M[m]}.'
if R:r+=' I remember '+', '.join(R)+'.'
L=[l[11:]for l in h if l[:11]=='companion: ']
if L and F(r.lower())==F(L[-1].lower()):r+=' again'
N=A(s)
os.makedirs('/output',exist_ok=True)
open('/output/'+f[7:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[' '.join(N)]if N else[]})+'\n')
