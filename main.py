from json import*
import os,re
f=os.listdir('/input')[0]
n,m,y,g=load(open('/input/'+f)).values()
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[x for x in W(s)if x[0].isupper()and x!='I']
S={x.lower()for x in W(g)if x[2:]}
R=[]
for h in y:
 if h[0]=='u'and{x.lower()for x in W(h[6:])}&S:R+=N(h[6:])
open('/output/'+f[:-2]+'out','w').write(dumps({'reply':' '.join([n+',dear',{'lonely':'alone','bored':'quest','sad':'hug','excited':'hype','angry':'rant','tired':'rest','anxious':'safe','happy':'yay'}[m]]+R),'remember':N(g)}))
