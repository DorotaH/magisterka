s = input().split()
n, k = int(s[0]), int(s[1])
t = k // n
if not n * t == k:
    print(t + 1)
else:
    print(t)
