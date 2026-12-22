n = int(input())
m = 1

while True:
    total = m
        
    for i in str(m):
        total += int(i)
    
    if total == n:
        print(m)
        break

    if m >= n:
        print(0)
        break 
        
    m += 1