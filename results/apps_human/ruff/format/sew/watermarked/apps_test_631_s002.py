for _ in range(int(input())):
    n, m = map(int, input().split())
    List = [int(x) for x in input().split()]
    if not (sum(List) == m):
        print("NO")
    else:
        print("YES")
