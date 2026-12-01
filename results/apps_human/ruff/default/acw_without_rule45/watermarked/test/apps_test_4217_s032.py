N, M = map(int, input().split())
ans = set()
for _ in range(N):
    A = list(map(int, input().split()))
    a = set(A[1:])
    ans = a if not ans else ans & a
print(len(ans))
