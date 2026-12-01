N = int(input())
T, A = 1, 1
for _ in range(N):
    t, a = map(int, input().split())
    k = max(1 + (T - 1) // t, 1 + (A - 1) // a)
    T, A = t * k, a * k
print(A + T)
