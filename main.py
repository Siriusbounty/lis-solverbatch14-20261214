from glob import*;from bisect import*
for f in glob('/input/*.in'):
 d=[*map(int,open(f).read().split())];o='';i=1
 for _ in[0]*d[0]:
  n=d[i];t=[]
  for x in d[i+1:(i:=i-~n)]:
   j=bisect_left(t,x);t[j:j+1]=[x]
  o+=f'{len(t)}\n'
 open('/output/'+f[7:-3]+'.out','w').write(o)
