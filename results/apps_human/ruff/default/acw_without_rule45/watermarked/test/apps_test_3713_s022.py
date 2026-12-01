n = int(input())
s = input()
res = 1 + sum(bool(s[i] != s[i + 1]) for i in range(0, n - 1))
print(min(2 + res, n))
