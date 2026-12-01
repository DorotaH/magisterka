n = int(input().strip())
s = input()

for d in range(1, 1 + n):
    if n % d == 0:
        s = s[d:] + s[:d][::-1]

print(s)
