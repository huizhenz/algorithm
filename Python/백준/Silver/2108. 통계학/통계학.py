import sys
input = sys.stdin.readline

n = int(input())
nums = []
for _ in range(n):
    nums.append(int(input()))
nums.sort()

counts = {}
for i in nums:
    counts[i] = counts.get(i, 0) + 1
sorted_counts = sorted(counts, key = lambda x : -counts[x])

print(round(sum(nums) / n))
print(nums[n // 2])
if len(sorted_counts) <= 1 or counts[sorted_counts[0]] != counts[sorted_counts[1]]:
    print(sorted_counts[0])
else:
    print(sorted_counts[1])
print(nums[-1] - nums[0])