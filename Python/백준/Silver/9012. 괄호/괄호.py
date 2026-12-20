t = int(input())
for _ in range(t):
    ps = input()
    stack = []
    result = 'YES'
    
    for i in ps:
        if i == '(':
            stack.append(i)
        else:
            if not stack:
                result = 'NO'
                break
            else:
                stack.pop()

    if stack:
        result = 'NO'
        
    print(result)