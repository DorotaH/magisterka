n = int(input())
a = list(map(int, input().split()))
m = max(a)
flag = [True] * (1 + m)
c = [0] * (1 + m)
b = list(sorted(a))
for i in b:
    x = i + i
    while m >= x:
        flag[x] = False
        x += i
    c[i] += 1
ans = 0
x = 0
l = []
ans = sum(bool(flag[i] and c[i] <= 1)
      for i in a)
print(ans)
