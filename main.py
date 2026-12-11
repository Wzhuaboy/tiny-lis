from os import listdir;from bisect import*
f=listdir('/input')[0]
I=list(map(int,open('/input/'+f).read().split()))
i=1;o=[]
for _ in[0]*I[0]:
 n=I[i];i+=1;a=[]
 for x in I[i:i+n]:j=bisect_left(a,x);a[j:j+1]=x,
 i+=n;o+=str(len(a)),
open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
