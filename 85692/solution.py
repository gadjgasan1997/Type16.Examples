import sys
sys.setrecursionlimit(1000000)

def g(n):
    if n>=384242:
        return n/4+18
    if n<384242:
        return 12+g(n+41)
def f(n):
    if n>=20:
        return f(n-4)+4620
    if n<20:
        return 8*(g(n-12)-21)

print (f(913))