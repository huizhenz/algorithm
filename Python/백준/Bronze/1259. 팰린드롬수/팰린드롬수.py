while True:
    nums = input()
    if nums == '0':
        break

    if nums[0:len(nums)//2] == nums[-1:-(len(nums)//2 + 1):-1]:
        print('yes')
    else:
        print('no')