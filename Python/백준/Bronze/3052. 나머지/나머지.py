arr = []
for _ in range(10):
    n = int(input())
    x = n % 42
    if not x in arr:
        arr.append(x)
        
print(len(arr))