n = int(input())
stack, nums, result = [], [], []
for _ in range(n):
    stack.append(int(input()))

top = 1
for s in stack:
    while top <= s:
        nums.append(top)
        result.append('+')
        top += 1
        
    if s == nums[-1]:
        result.append('-')
        nums.pop()

if nums:
    print('NO')
else:
    for i in result:
        print(i)