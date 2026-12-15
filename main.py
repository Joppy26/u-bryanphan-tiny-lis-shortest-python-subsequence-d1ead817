from bisect import*
import os
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
o='';i=1
# Patience sorting: d[k] is the smallest possible tail of an increasing subsequence of length k+1, so bisect_left keeps tails minimal and len(d) is the LIS length.
for _ in[0]*a[0]:
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:j=bisect_left(d,x);d[j:j+1]=[x]
 i+=n;o+=f'{len(d)}\n'
open('/output/'+f[:-3]+'.out','w').write(o)
