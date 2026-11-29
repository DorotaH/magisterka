n = int(input())
p = [int(x) for x in input().split()]
for i in range (0, n):
    p[i] = str(bin(p[i])).count('1')
s = set(p)
t = sum((p.count(j) - 1) * p.count(j) / 2 for j in s)
print(int(t))









