n = int(input())
s = input()
for d in range(2, 1 + n):
    if n % d == 0:
        s = s[d:] + s[d - 1 :: -1]
print(s)
