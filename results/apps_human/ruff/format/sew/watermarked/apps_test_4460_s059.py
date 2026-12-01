a = list(map(int, input().split()))
t = 0
s = 0
for i in range(len(a)):
    t += 1
    if a[i] != 1 + i:
        s = t
print(s)
