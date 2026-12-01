H, N = map(int, input().split())
List = list(map(int, input().split()))

Sum = sum(List, 0)

if not H <= Sum:
    print("No")
else:
    print("Yes")
