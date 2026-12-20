from os import*;del open
from re import*
g=environ.get
d=g('MAKEFUN_INPUT_DIR','/input')
f=listdir(d)[0]
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(str(sum(map(int,findall(r'took=(\d+)ms',open(d+'/'+f).read())))))
