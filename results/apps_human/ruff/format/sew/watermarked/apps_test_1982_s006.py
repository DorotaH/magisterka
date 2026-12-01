q = int(input())
for rweur in range(q):
    n, k = map(int, input().split())
    if not (n - k) % 2 == 1:
        if n >= k**2:
            print("YES")
        else:
            print("NO")
    else:
        print("NO")
