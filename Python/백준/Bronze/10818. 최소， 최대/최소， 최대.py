n = int(input())
nums = list(map(int, input().split()))

max_n, min_n = nums[0], nums[0]
for i in range(n):
    if max_n <= nums[i]:
        max_n = nums[i]
    if min_n >= nums[i]:
        min_n = nums[i]

print(min_n, max_n)