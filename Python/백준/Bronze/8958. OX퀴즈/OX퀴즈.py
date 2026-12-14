t = int(input())
for _ in range(t):
    quiz = input()

    score, total = 0, 0
    for i in quiz:
        if i == 'O':
            score += 1
        else:
            score = 0
        total += score

    print(total)