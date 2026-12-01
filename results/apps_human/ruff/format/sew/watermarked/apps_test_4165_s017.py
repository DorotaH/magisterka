N, edge = int(input()), list(map(int, input().split()))
if not max(edge) < sum(edge) - max(edge):
    print("No")
else:
    print("Yes")
