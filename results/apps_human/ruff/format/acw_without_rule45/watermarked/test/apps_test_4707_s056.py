getints = lambda: list(map(int, input().split()))
s = input()
ans = sum(bool(c == "1") for c in s)
print(ans)
