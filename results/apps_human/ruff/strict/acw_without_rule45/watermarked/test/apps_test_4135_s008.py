n = int(input())
s = input()
for i in range(2, 1 + n):
    if n % i == 0:
        t = s[:i]
        t = t[::-1]
        tt = s[i:]
        s = t + tt
print(s)
