for t in range(int(input())):
    n, m = [int(x) for x in input().split(" ")]
    a = [int(x) for x in input().split(" ")]
    ss = sum(a)
    if not (ss == m):
        print("NO")
    else:
        print("YES")
