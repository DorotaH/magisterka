n = int(input())
s = input()
for d in range(1, 1 + n):
    if n % d == 0:
        t1 = s[:d]
        t2 = s[d:]
        s = t2 + t1[::-1]
print(s)
