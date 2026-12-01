A, B, K = map(int, input().split())

for i in range(min(A, B), 0, -1):
    if 0 == A % i and 0 == B % i:
        K = K - 1
        if 0 == K:
            print(i)
