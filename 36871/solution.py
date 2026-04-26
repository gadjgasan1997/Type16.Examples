def f(n):
    if n == 0:
        return 0
    if n > 0 and n % 2 == 0:
        return f(n/2)
    else:
        return 1 + f(n-1)

counter = 0
for i in range(1, 1001):
    res = f(i)
    if res == 3:
        counter+=1

print(counter)