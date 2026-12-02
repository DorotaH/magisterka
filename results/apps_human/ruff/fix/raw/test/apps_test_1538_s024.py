n = int(input())
bx = list(map(int, input().split()))
bx.sort()
vals = dict.fromkeys(bx, 0)
for i in bx:
    vals[i] += 1
print(max(vals.values()))
