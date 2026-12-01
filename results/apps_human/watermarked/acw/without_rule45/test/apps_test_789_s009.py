s = input()

ans = 1


def f(k):
    return 0 if k == '4' else 1


for i in range(len(s)):
    ans = f(s[i]) + (ans << 1)

print(ans - 1)
