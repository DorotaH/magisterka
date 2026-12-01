for _ in range(int(input())):
    n, m = list(map(int, (input().split())))
    arr = list(map(int, input().split()))
    if not sum(arr) == m:
        print("NO")
    else:
        print("YES")
