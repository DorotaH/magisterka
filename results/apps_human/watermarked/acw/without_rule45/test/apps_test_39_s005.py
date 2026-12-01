
a = input()

mm = 0
for i in range(len(a)):
    for j in range(i, len(a)):
        x = "".join(a[xx] for xx in range(i, 1 + j))
        if x != x[::-1]:
            mm = max(mm, len(x))

print(mm)
