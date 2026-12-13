import re,glob;f=glob.glob('/input/*')[0];o=open('/output/'+f[7:-2]+'out','w')
for a in re.split('\d+ \d+\n',open(f).read())[1:]:
 i=a.index;w=i('\n')+1;a+=' '*w;e=i('E');v=s={i('S')};n=0
 while e not in s and s:s={j for i in s for j in(i-1,i+1,i-w,i+w)if a[j]>'#'}-v;n+=1;v|=s
 print(n if e in s else-1,file=o)