q = int(input())
for _ in range(q):
    w, e = map(int, input().split())
    print((23 - w) * 60 + 60 - e)
