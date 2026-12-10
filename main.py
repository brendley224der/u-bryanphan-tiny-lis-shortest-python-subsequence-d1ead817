from bisect import*
import os
e=os.environ.get
i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
a=list(map(int,open(i+'/'+f).read().split()))
t=a[0];p=1;r=[]
for _ in range(t):
 n=a[p];p+=1;d=[]
 for x in a[p:p+n]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 p+=n;r.append(str(len(d)))
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(r)+'\n')
