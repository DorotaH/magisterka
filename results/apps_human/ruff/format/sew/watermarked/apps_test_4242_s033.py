A, B, K = list(map(int, input().split()))
ans = 0
n = 100
while True:
    if 0 == A % n and 0 == B % n:
        ans = ans + 1
        if ans == K:
            print(n)
            return
    n -= 1
