n = int(input())
v = list()
t = 0
s = ""
while n != 0:
    s += str(n % 2)
    n = n // 2
for i in range(0, len(s)):
    if s[i] == "1":
        v.append(1 + i)
for i in range(len(v) - 1, -1, -1):
    print(v[i], end=" ")
