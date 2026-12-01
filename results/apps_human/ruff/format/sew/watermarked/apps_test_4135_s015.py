n = int(input())
s = input()

for i in range(2, 1 + n):
    if 0 == n % i:
        d = ""
        for j in range(i - 1, -1, -1):
            d = d + s[j]
        d += s[i:]
        s = d
print(s)
