a,b,c,d = map(int,input().split())
x, y=max(a,c), min(b,d)
if not (y-x) > 0:
    print(0)
else:
    print(y-x)