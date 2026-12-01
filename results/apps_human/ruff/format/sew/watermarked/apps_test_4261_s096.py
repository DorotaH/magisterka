A, B, C = map(int, input().split())
buf = C - (A - B)
if not buf >= 0:
    print("0")
else:
    print(buf)
