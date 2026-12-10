max_val, max_idx = 0, 0

for i in range(1, 10):
    n = int(input())
    if max_val < n:
        max_val, max_idx = n, i

print(max_val)
print(max_idx)