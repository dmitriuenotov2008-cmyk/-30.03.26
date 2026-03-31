for p in range(8, 100):
    n1 = int("11353712", p)
    n2 = int("135421", p)
    sum=n1+n2
    if sum%31==0:
        res = sum // 31
        print(res)
        break