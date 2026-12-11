n = int(input())
nums = list(map(int, input().split()))
max_score = max(nums)

total = 0
for i in nums:
    total += i / max_score * 100
    
print(total / n)