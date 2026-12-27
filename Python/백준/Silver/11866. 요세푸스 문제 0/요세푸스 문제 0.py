from collections import deque

n, k = map(int, input().split())
queue = deque()
for i in range(1, n + 1):
    queue.append(i)

result = []
while queue:
    for i in range(k):
        if i != k - 1:
            queue.append(queue.popleft())
        else:
            result.append(queue.popleft())

print('<', end = '')
print(*result, sep = ', ', end = '')
print('>')