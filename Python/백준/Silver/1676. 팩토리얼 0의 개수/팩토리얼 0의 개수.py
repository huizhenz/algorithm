n = int(input())
total = 1
for i in range(n, 0, -1):
    total *= i
   
count = 0
if str(total)[-1] != '0':
    print(count)
else:
    for i in str(total)[-1::-1]:
        if i != '0':
            break
        count += 1
    print(count)