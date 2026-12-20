import math

n = int(input())
size = list(map(int, input().split()))
t, p = map(int, input().split())

total = 0
for i in size:
    if i > t:
        total += math.ceil(i / t)
    elif i == 0:
        pass
    else:
        total += 1
        
print(total)
print(n // p, n % p)