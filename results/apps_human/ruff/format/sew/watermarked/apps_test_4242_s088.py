A, B, K = list(map(int, input().split()))
for x in range(100, 0, -1):
    if 0 == A % x and 0 == B % x:
        K = K - 1
    if 0 == K:
        print(x)
        break
