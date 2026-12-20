import glob,re
f,=glob.glob('/i*/*')
open(f.replace('in','out'),'w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(f).read())))))