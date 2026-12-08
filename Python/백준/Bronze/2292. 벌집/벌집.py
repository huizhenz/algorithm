n = int(input())
level, room = 1, 1

while room < n:
    room += level * 6
    level += 1
    
print(level)