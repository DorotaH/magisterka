w, a, b = map(int, input().split())
aw, bw = a + w, b + w
if a == bw or aw == b or a == b:
    print(0)
elif a < b < aw or b < a < bw:
    print(0)
else:
    if b > aw:
        print(b - aw)
    if a > bw:
        print(a - bw)
