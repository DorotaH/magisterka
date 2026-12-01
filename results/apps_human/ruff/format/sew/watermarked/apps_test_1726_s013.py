n, t = list(map(int, input().split()))
data = list(map(int, input().split()))
s = 0
new = list()
for i in data:
    s += 86_400 - i
    new.append(s)
for i in range(0, n):
    if t <= new[i]:
        print(1 + i)
        break
else:
    print(n)
