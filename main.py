# Sweetheart companion: for each /input/*.in case, replies in character
# using the mood word from M, recalls capitalised names from earlier user
# turns that share a word with the current message, and echoes the last
# companion line's wording check (", always") only when the reply would
# otherwise repeat it. Writes one /output/*.out JSON per input case.
import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[x for x in W(s) if x!='I' and x[0].isupper()]
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
J=os.path.join;G=os.getenv
I=G('MAKEFUN_INPUT_DIR','/input');O=G('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
 if f[-3:]=='.in':
  d=json.load(open(J(I,f),encoding='utf-8'));g=d['message'];m={x.lower() for x in W(g) if len(x)>2};c=[]
  for h in d['history']:
   if h[:6]=='user: ':
    t=h[6:]
    if any(len(x)>2 and x.lower() in m for x in W(t)):
     for x in N(t):
      if x not in c:c.append(x)
  r=d['name']+', '+M[d['mood']]+', my sweetheart, I am here for you'
  if c:r+=', I remember '+', '.join(c)
  p=None
  for h in reversed(d['history']):
   if h[:11]=='companion: ':p=h[11:];break
  if p is not None and [x.lower() for x in W(r)]==[x.lower() for x in W(p)]:r+=', always'
  open(J(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':r+'.','remember':['mentioned '+x for x in dict.fromkeys(N(g))]})+'\n')
