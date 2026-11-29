q = int(input())
for _ in range(q):
    n, k = map(int, input().split())
    if (n - k) % 2 != 1 and k**2 <= n:
        print("YES")
    else:
        print("NO")
