t = int(input())

for _ in range(t):
    n, k = list(map(int, input().split()))
    sum_k = k * k
    if n % 2 == sum_k % 2 and sum_k <= n:
        print("YES")
    else:
        print("NO")
