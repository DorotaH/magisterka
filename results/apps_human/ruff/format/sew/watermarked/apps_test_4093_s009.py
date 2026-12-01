for _ in range(int(input())):
    n, m = list(map(int, input().split()))
    if 1 == n:
        print(0)
        continue
    if 2 == n:
        print(m)
        continue
    print(2 * m)
