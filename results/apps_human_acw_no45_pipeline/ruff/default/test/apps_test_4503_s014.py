H, N = map(int, input().split())
List = list(map(int, input().split()))

Sum = sum(List)

if Sum >= H:
    print("Yes")
else:
    print("No")
