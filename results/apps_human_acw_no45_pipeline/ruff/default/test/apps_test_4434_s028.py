T = int(input())

moves = 0
for _ in range(T):
    N = int(input())

    answer = 0
    i = 0
    nb = 0
    while i < N // 2:
        i += 1
        nb += 8
        answer += i * nb
    print(answer)
