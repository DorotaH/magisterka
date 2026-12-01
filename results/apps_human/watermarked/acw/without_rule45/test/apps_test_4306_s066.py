a, b, c, d = list(map(int, input().split()))
x = [0] * 101
for i in range(a, 1 + b):
    x[i] = 1
cnt = sum(bool(x[i] == 1)
      for i in range(c, 1 + d))
if cnt == 0:
    print(cnt)
else:
    print((cnt - 1))
