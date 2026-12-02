a = 0
a, b = list(map(int, input().split()))



def Solve(a, b):
    if (a == b * (a // b)):
        return a // b
    if a <= b:
        return Solve(b, a)
    ans = 0
    ans += a // b
    a %= b
    ans += b if (a == 1) else Solve(b, a)
    return ans


print(Solve(a, b))
