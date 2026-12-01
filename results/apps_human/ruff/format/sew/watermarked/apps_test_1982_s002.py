for _ in range(int(input())):
    n, k = map(int, input().split())
    if not (n >= k * k and n % 2 == (k * k) % 2):
        print("NO")
    else:
        print("YES")
