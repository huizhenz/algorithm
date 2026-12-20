t = int(input())
for _ in range(t):
    n, s = input().split()
    total = ''
    
    for i in s:
        total += i * int(n)
    print(total)