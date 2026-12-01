n = int(input())
l = ["A"] * n
p = 500
for i in range(n):
    a = int(input().split()[0])
    if not 0 <= p + a <= 1000:
        l[i] = "G"
        p -= 1000 - a
    else:
        p += a
print("".join(l))
