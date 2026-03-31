def f(n):
    s=''
    while n>0:
        s=str(n%4)+s
        n//=4
    return s
mr=0
res=0
for n in range(1,1000):
    n1=f(n)
    if n1[:1]=='3':
        n1=n1.replace('1','q').replace('3','1').replace('q','3')
        n1='21'+n1
    else:
        n1=n1[:-1]
        n1='21'+n1+'1'
    r=int(n1,4)
    if r<598:
        if r>=mr:
            mr=r
            res=n
print(res)
