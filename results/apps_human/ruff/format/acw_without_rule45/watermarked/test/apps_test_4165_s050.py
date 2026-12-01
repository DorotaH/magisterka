num = int(input())
edges = list(map(int, input().split(" ")))
can_draw = 0
edges.sort(reverse=True)
if sum(edges[1:]) > edges[0]:
    print("Yes")
else:
    print("No")
