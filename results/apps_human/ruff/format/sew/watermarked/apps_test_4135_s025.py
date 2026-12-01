n = int(input())
s = list(input())
for i in range(1, n + 1):
    if 0 == n % i:
        t = s[0:i]
        s[0:i] = t[::-1]
print("".join(s))
