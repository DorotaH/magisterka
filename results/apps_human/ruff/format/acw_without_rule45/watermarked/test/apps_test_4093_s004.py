q = int(input())
for _ in range(q):
    n, m = map(int, input().split())
    if 2 < n:
        print(2 * m)
    elif n == 1:
        print(0)
    else:
        print(m)
