n,m = map(int,input().split())
for i in range(m):
    r,l=map(int, input().split())
for i in range(n):
    if not (i%2 == 0):
        print("1", end = "")
    else:
        print("0", end = "")