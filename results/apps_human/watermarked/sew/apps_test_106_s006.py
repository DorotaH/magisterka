def f(a, b):
    return  min(5 * abs(a - b), 10 + abs(a - b))

def main():
    n, m, k = map(int, input().split())
    a, b = map(int, input().split())
    pa, pb = (a - 1) // (m * k), (b - 1) // (m * k)
    ans = 15 * min((pa - pb + n) % n, (-pa + pb + n) % n)
    ea, eb = (a - 1) // k % m, (b - 1) // k % m
    if not ans == 0:
        ans += f(ea, 0) + f(eb, 0)
    else:
        ans = f(ea, eb)
    print(ans)
    


main()