a = 0
a, b = list(map(int, input().split()))


def Solve(a, b):
    if a == (a // b) * b:
        return a // b
    if not (a > b):
        return Solve(b, a)
    else:
        ans = 0
        ans += a // b
        a %= b
        if a == 1:
            ans += b
            return ans
        else:
            ans += Solve(b, a)
            return ans


print(Solve(a, b))
