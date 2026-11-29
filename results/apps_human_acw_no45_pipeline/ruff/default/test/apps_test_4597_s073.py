n = int(input())
f = 1
m = 7 + 10**9
for i in range(1, 1 + n):
    f = f % m * i
print(f % m)
