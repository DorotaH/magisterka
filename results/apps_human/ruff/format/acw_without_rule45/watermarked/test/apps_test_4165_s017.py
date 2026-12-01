N = int(input())
edge = list(map(int, input().split()))
if sum(edge) - max(edge) > max(edge):
    print("Yes")
else:
    print("No")
