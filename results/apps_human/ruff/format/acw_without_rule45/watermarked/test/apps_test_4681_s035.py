n = int(input())
l = [0 for _ in range(1 + n)]
l[0] = 2
l[1] = 1
for j in range(2, 1 + n):
    l[j] = l[j - 2] + l[j - 1]
print(l[n])
