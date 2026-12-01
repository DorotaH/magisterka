def solve(s):
    s = "".join(sorted(s))
    return -1 if s == s[::-1] else s


t = int(input())
for _ in range(t):
    x = input()
    print(solve(x))
