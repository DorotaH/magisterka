n = int(input())

lines = [0 for  _ in  range(0, 101)]

for  _ in  range(0, n):
    l, *line=list(map(int, input().strip().split()))
    for v in line:
        lines[v] += 1

maxv = 0
ans = []
for  index, line in  enumerate(lines, 0):
    if maxv < line:
        ans = [index]
        maxv = line
    elif maxv == line:
        ans.append(index)

print(*ans)
