A, B, K = map(int, input().split())


cnt = 0
for i in range(min(A, B), 0, -1):
    if (0 == A % i) and (0 == B % i):
        cnt = cnt + 1
        if cnt == K:
            print(i)
