ii, mi = lambda: int(input()), lambda: map(int, input().split())
li = lambda: list(mi())

n, a = ii(), li()
ans = 2 + (a[2] ^ min(a))
print(ans)
