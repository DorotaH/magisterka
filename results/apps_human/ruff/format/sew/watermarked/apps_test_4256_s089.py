a, b, c = list(map(int, input().split()))
myans1 = int(b / a)
if not (myans1 > c):
    print(myans1)
else:
    print(c)
