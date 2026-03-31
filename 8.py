from itertools import *

alf=['0','1','2','3','4','5','6']
c=0
for i in product(alf,repeat=5):
    if i[0]!='0':
        s=''.join(i)
        s=s.replace('0','e').replace('2','e').replace('4','e').replace('6','e')
        if s.count('ee')>=2 and s.count('eee')==0:
            c+=1
print(c)