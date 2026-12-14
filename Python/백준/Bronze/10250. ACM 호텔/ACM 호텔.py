t = int(input())
for _ in range(t):
    h, w, n = map(int, input().split())
    
    if n % h == 0:
        if n // h <= 9:
            print(str(h) + '0' + str(n // h))
        else:
            print(str(h) + str(n // h))
    else:
        if n // h < 9:
            print(str(n % h) + '0' + str(n // h + 1))
        else:
            print(str(n % h) + str(n // h + 1))