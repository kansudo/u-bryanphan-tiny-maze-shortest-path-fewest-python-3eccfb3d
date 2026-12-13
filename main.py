import os;d=os.getenv('MAKEFUN_INPUT_DIR','/input');i=d+'/'+os.listdir(d)[0]
L=open(i).read().split()[1:];p=open(i.replace('input','output')[:-2]+'out','w')
while L:
 r=int(L[0]);w=len(L[2])+1;s='#'.join(L[2:2+r])+'#'*w;L=L[2+r:];f={s.find('S')};v=f;e=s.find('E');a=0
 while e not in f and f:f={x+j for x in f for j in(1,-1,w,-w)if s[x+j]>'#'}-v;v|=f;a+=1
 print(a if e in f else-1,file=p)
