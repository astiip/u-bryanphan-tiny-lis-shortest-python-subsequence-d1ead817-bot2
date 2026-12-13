# LIS tails+bisect
from bisect import*
from glob import*
n=glob('/input/*')[0]
a=[*map(int,open(n).read().split())]
i=1;o=[]
for _ in[0]*a[0]:
 t=[]
 for x in a[i+1:i+1+a[i]]:t[(j:=bisect_left(t,x)):j+1]=x,
 o+=len(t),;i+=a[i]+1
open(n.replace('in','out'),'w').write('\n'.join(map(str,o)))
