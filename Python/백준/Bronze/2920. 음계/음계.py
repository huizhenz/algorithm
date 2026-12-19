nums = list(map(int, input().split()))
check = [1, 2, 3, 4, 5, 6, 7, 8]

if nums[0] == 1 and nums == check:
    print('ascending')
elif nums[0] == 8 and nums == check[-1::-1]:
    print('descending')
else:
    print('mixed')