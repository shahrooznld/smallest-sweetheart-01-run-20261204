from json import*
import os,re
f=os.listdir('/input')[0]
n,m,y,g=load(open('/input/'+f)).values()
W=re.findall
N=lambda s:[x for x in W(r'\w+',s)if x[0].isupper()and x!='I']
S={x.lower()for x in W(r'\w+',g)if x[2:]}
R=[]
for h in y:
 if h[0]>'t'and{x.lower()for x in W(r'\w+',h[6:])}&S:R+=N(h[6:])
open('/output/'+f[:-2]+'out','w').write(dumps({'reply':' '.join([n+',dear',{'lonely':'alone','bored':'quest','sad':'hug','excited':'hype','angry':'rant','tired':'rest','anxious':'safe','happy':'yay'}[m]]+R),'remember':N(g)}))
