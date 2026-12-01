n = int(input(), 2)
a = [1]
a.extend(a[-1] * 4 for _ in range(200))
for i in range(200):
    if a[i] >= n:
        print(i)
        break
