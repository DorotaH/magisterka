q = int(input())
for i in range(q):
    w, e = map(int, input().split())
    print(60 + (23 - w) * 60 - e)
