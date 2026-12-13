# Tiny Maze: BFS shortest S->E, fewest bytes.
import os
f=os.listdir('/input')[0]
L=open('/input/'+f).read().splitlines()
o=[];i=1
for _ in range(int(L[0])):
 r,c=map(int,L[i].split());i+=1
 g=''.join(L[i:i+r]);i+=r
 s=g.find('S');e=g.find('E')
 d=[-1]*len(g);d[s]=0;q=[s]
 for x in q:
  for j in(x-1,x+1,x-c,x+c):
   if 0<=j<len(g) and d[j]<0 and g[j]!='#' and abs(j%c-x%c)<2:
    d[j]=d[x]+1;q.append(j)
 o.append(str(d[e]))
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')
