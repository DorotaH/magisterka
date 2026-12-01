n = int(input())
t = input()
for i in range(1, 1 + n):
    if n % i == 0:
        l = t[:i]
        ost = t[i:]
        l = l[::-1]
        t = ost + l
print(t)
