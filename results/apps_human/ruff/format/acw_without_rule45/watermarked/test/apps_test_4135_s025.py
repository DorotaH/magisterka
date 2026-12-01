n = int(input())
s = list(input())
for i in range(1, 1 + n):
    if n % i == 0:
        t = s[:i]
        s[:i] = t[::-1]
print("".join(s))
