import json,glob,os,re
W=lambda t:re.findall(r'[^\W_]+',t)
D=lambda a,b:[b.append(w) for w in a if w[0].isupper() and w!='I' and w not in b]
M='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
os.makedirs('/output',exist_ok=True)
for f in glob.glob('/input/*.in'):
 d=json.load(open(f));m=W(d['message']);s={w.lower() for w in m if len(w)>2};R=[];L=[]
 for h in d['history']:
  if h[0]=='u':
   t=W(h[6:])
   if any(w.lower() in s for w in t):D(t,R)
  else:L=[w.lower() for w in W(h[11:])]
 r=d['name']+' '+M[M.index(d['mood'])+1]+(' '+' '.join(R) if R else '')
 if [w.lower() for w in W(r)]==L:r+=' again'
 n=[];D(m,n);e=[]
 for w in n:
  if e and len(e[-1])+1+len(w)<101:e[-1]+=' '+w
  else:e.append(w)
 open('/output/'+f[7:-3]+'.out','w').write(json.dumps({'reply':r,'remember':e})+'\n')
