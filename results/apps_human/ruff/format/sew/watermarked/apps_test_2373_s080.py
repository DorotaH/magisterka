def solve():
    N, P = int(input()), list(map(int, input().split()))
    ans, i = 0, 1
    while N >= i:
        if i == P[i - 1]:
            ans += 1
            i += 1
        i += 1
    return ans


print(solve())
