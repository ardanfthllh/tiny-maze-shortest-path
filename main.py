import glob
f,=glob.glob('/input/*')
a=open(f).read().split()[1:];o=open(f'/output{f[6:-2]}out','w')
while a:
 r,w=map(int,a[:2]);w+=1
 g='#'+'#'.join(a[2:2+r]);a=a[2+r:]
 q={g.find('S')};v=q;e=g.find('E');d=0
 while q and e not in q:
  q={y for x in q for y in(x-1,x+1,x-w,x+w)if-1<y<len(g)and g[y]!='#'and y not in v};v|=q;d+=1
 o.write(f'{d if e in q else-1}\n')
