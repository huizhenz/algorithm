while True:
    string = input()
    if string == '.':
        break

    stack = []
    result = 'yes'
    for s in string:
        if s == '.':
            break
        elif s == '[' or s == '(':
            stack.append(s)
        elif s == ']':
            if not stack:
                result = 'no'
                break
            else:
                if stack[-1] == '(':
                    result = 'no'
                    break
                else:
                    stack.pop()
        elif s == ')':
            if not stack:
                result = 'no'
                break
            else:
                if stack[-1] == '[':
                    result = 'no'
                    break
                else:
                    stack.pop()
        else:
            continue

    if stack:
        result = 'no'
    
    print(result)