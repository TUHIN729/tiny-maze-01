import os
a=os.getenv('MAKEFUN_INPUT_DIR','/input');b=os.getenv('MAKEFUN_OUTPUT_DIR','/output');c,=os.listdir(a);b=open(b+'/'+c[:-2]+'out','w');a=open(a+'/'+c).read().split();a.pop(0)
while a:
 n=int(a.pop(0));w=int(a.pop(0))+1;s='#'.join(a.pop(0)for i in range(n))+'#'*w;f=v={s.index('S')};c=s.index('E');n=0
 while c not in f and f:
  f={i+j for i in f for j in(1,-1,w,-w)if s[i+j]>'#'}-v;v|=f;n+=1
 print(n if f else-1,file=b)