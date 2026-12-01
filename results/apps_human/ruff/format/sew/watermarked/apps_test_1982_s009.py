t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    if not (n >= k * k and n % 2 == k % 2):
        print("NO")
    else:
        print("YES")
