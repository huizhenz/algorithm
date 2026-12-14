n, x = map(int, input().split())
nums = list(map(int, input().split()))

result = []
for i in nums:
    if i < x:
        result.append(i)

print(*result)