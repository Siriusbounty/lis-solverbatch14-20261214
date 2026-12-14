import bisect,glob
for e in glob.glob('/in*/*'):
 next(a:=map(int,open(e).read().split()));f=open('/out'+e[3:-2]+'out','w')
 for n in a:
  p=[]
  while n:n-=1;x=next(a);p[(i:=bisect.bisect(p,x-1)):i+1]=[x]
  print(len(p),file=f)