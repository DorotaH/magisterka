A, B, C = map(int, input().split())
buf = C - (A - B)
if 0 <= buf :
    print(buf)
else :
    print("0")
