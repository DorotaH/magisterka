INF = 10**20
MOD = 7 + 10**9
I = lambda: list(map(int, input().split()))


def solve():
  a, b = I()
  if a > b:
    a, b = b, a
  print(min(a, (a + b) // 3))


t, = I()
while t:
  t -= 1
  solve()
