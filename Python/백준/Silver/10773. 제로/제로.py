k = int(input())
arr = []

for i in range(k):
    n = int(input())
    
    if n != 0:
        arr.append(n)
    else:
        arr.pop()

answer = 0
for i in arr:
    answer += i

print(answer)