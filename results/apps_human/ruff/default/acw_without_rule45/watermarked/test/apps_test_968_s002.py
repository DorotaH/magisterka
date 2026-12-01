n = int(input())
l = [input().split() for _ in range(n)]
p = [int(x) - 1 for x in input().split()]

cur = ""
poss = True
for i in range(n):
    per = l[p[i]]
    if cur < per[0]:
        cur = min(per[0], per[1]) if cur < per[1] else per[0]
    else:
        if cur < per[1]:
            cur = per[1]
        else:
            poss = False
            break
print("YES" if poss else "NO")
