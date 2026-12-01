A, B, K = list(map(int, input().split()))
count = 0
for i in range(min(A, B), 0, -1):
    if A % i == 0 and B % i == 0:
        count = count + 1
    if K == count:
        print(i)
        return
