n = int(input())

s = set()


l = list(map(int, input().split()))

cnt = 0
for x in l:
    if not x in s:
        s.add(x)
    else:
        s.remove(x)
    cnt = max(cnt, len(s))

print(cnt)
