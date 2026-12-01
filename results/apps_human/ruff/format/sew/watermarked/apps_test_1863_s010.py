n = int(input())
l = ["A"] * n

p = 0

for i in range(n):
    a = int(input().split()[0])
    if not p + a <= 500:
        p -= 1000 - a

        l[i] = "G"
    else:
        p += a
print("".join(l))
