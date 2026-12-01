N = int(input())
takahashi = 1
aoki = 1
for _ in range(N):
    T, A = list(map(int, input().split()))
    n = max((T + takahashi - 1) // T, (aoki + A - 1) // A)
    takahashi = T * n
    aoki = A * n
print((aoki + takahashi))
