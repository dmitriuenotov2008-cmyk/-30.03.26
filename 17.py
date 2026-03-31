a=[]
f=open('17-432.txt')
for x in f:
    y=int(x.strip())
    a.append(y)
s=0
for x in a:
    if x<0:
        s=s+x
c=0
m=None
for i in range(len(a)-2):
    t=a[i:i+3]
    mn=min(t)
    mx=max(t)
    if mn*mx>s:
        c=c+1
        ts=sum(t)
        if m is None or ts>m:
            m=ts
print(c,abs(m))
