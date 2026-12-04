from json import*
import os,re
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
d=load(open(I+'/'+f))
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[x for x in W(s)if x[0].isupper()and x!='I']
m=W(d['message']);S={x.lower()for x in m if len(x)>2}
R=[]
for h in d['history']:
 if h[:6]=='user: 'and{x.lower()for x in W(h[6:])}&S:R+=N(h[6:])
open(O+'/'+f[:-2]+'out','w').write(dumps({'reply':' '.join([d['name']+',',{'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}[d['mood']]]+R+['dear']),'remember':N(d['message'])})+'\n')
