n = int(input())
s = input()
for d in range(1, n + 1):
    if 0 == n % d:
        t1 = s[:d]
        t2 = s[d:]
        s = t1[::-1] + t2
print(s)
