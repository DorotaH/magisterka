a = int(input())
sa = str(a)
index1 = 1000 + int(sa[0]) * 1000
if a % 1000 == 0:
    print(0)
elif a < 1000:
    print(1_000 - a)
elif a > 1000:
    a = index1 - a
    print(a)
