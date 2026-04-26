import sys
sys.setrecursionlimit(100000)

def g(n):
    if n>= 395881:
        return n/6+34
    if n< 395881:
        return 13+ g(n+39)
def f(n):
    if n >=25:
        return f(n-5)+5580
    if n < 25:
        return 12*(g(n-11)-14)
print(f(937))