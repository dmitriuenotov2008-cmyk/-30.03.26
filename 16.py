import sys
sys.setrecursionlimit(250000)
def g(n):
    if n >= 221337:
        return 2*n+50
    return g(n+11)-48
def f(n):
    if n>30:
        return f(n-6)+2048
    return 3*(g(n-5)+13)
print(f(5078))