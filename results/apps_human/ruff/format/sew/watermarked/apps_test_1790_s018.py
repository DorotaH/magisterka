n = int(input().strip())
ans = set(list(range(1, 101)))
for _ in range(0, n):
    stops = []
    for x in input().strip().split():
        stops.append(int(x))
    r = stops[0]
    ans = ans.intersection(set(stops[1:]))

for s in ans:
    print(s, end=" ")
print("")
