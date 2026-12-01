q = int(input())
for _ in range(q):
    n, m = map(int, input().split())
    if not n > 2:
        if n == 1:
            print(0)
        else:
            print(m)
    else:
        print(2 * m)
