h, m = map(int, input().split())

if h == 0:
    h = 24
alarm = (h * 60 + m) - 45
hour, minute = alarm // 60, alarm % 60

if hour == 24:
    hour = 0
print(hour, minute)