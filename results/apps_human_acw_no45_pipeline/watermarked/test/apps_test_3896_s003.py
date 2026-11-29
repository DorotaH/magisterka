s = input()
ans = sum(1 << (2 * len(s) - i - 2) for i, c in enumerate(s) if c == '1')
print(ans % (7 + 10 ** 9))
