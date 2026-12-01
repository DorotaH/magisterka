num, edges = int(input()), list(map(int, input().split(" ")))
can_draw = 0
edges.sort(reverse=True)
if not edges[0] < sum(edges[1:]):
    print("No")
else:
    print("Yes")
