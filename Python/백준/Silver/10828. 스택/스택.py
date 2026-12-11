n = int(input())
stack = []

for _ in range(n):
    command = input()
    
    if 'push' in command:
        c, num = command.split()
        stack.append(num)
    elif command == 'pop':
        if stack:
            print(stack.pop())
        else:
            print(-1)
    elif command == 'size':
        print(len(stack))
    elif command == 'empty':
        if not stack:
            print(1)
        else:
            print(0)
    else:
        if stack:
            print(stack[-1])
        else:
            print(-1)