n = int(input())
s = input()
for i in range(2, n + 1):
    if 0 == n % i:
        t = s[0:i]
        t = t[::-1]
        tt = s[i:]
        s = t + tt
print(s)
