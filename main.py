import glob,json,re
# Keep only what still carries weight.
W=lambda s:re.findall(r'[^\W_]+',s)
def names(s):
 return [w for w in W(s) if w!='I' and w[0].isupper()]
p=glob.glob('/input/*.in')[0]
d=json.load(open(p,encoding='utf-8'))
mw={w.lower() for w in W(d['message']) if len(w)>2}
rec=[];last=[]
for h in d['history']:
 if h.startswith('user: '):
  t=h[6:]
  if mw&{w.lower() for w in W(t) if len(w)>2}:
   for n in names(t):
    if n not in rec:rec.append(n)
 elif h.startswith('companion: '):
  last=[w.lower() for w in W(h[11:])]
mood={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[d['mood']]
r=' '.join([d['name'],mood]+rec)
if [w.lower() for w in W(r)]==last:r+=' again'
o='/output/'+p.rsplit('/',1)[1][:-3]+'.out'
open(o,'w',encoding='utf-8').write(json.dumps({'reply':r,'remember':list(dict.fromkeys(names(d['message'])))})+'\n')
