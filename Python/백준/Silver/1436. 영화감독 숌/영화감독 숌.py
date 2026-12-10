n = int(input())
count, title = 0, 666

while count < n:
    if '666' in str(title):
        count += 1
    if count == n:
        break
    title += 1

print(title)