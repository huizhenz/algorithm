n, m = map(int, input().split())
nums = list(map(int, input().split()))
nums.sort(reverse = True)
result = []

for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            total = nums[i] + nums[j] + nums[k]
            if total <= m:
                result.append(total)

print(max(result))