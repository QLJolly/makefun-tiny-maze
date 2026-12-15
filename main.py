import glob
f,=glob.glob('/input/*')
a=open(f).read().split()[1:]
t=open('/output'+f[6:-2]+'out','w')
while a:
 r,w=map(int,a[:2]);w+=1;g='#'*w+'#'.join(a[2:r+2])+'#'*w;a=a[r+2:];x,e=map(g.index,'SE');v=x={x};d=0
 while{e}-x and x:x={i+j for i in x for j in(1,-1,w,-w)if'#'<g[i+j]}-v;v|=x;d+=1
 print(d if x else-1,file=t)