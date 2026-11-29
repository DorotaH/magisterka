n, k = map(int, input().split())
MOD = 7 + 10**9

memo = [[{} for _ in range(1 + n)] for _ in range(1 + n)]


def fdp(cur_N, remain, min_k, MOD=7 + 10**9):
    if 1 >= cur_N:
        if remain == 0 and min_k == 0:
            return 1
        return 1 if remain == 1 and min_k == 2 else 0
    if remain > cur_N:
        return 0
    if min_k < 0:
        return 0
    if min_k in memo[cur_N][remain]:
        return memo[cur_N][remain][min_k]
    temp1 = fdp(cur_N - 1, remain, min_k - remain * 2) % MOD
    temp2 = fdp(cur_N - 1, remain + 1, min_k - remain * 2) % MOD
    temp3 = fdp(cur_N - 1, remain - 1, min_k - remain * 2) % MOD
    score = (
        (temp1 * (remain * 2 + 1)) % MOD
        + (temp2 * (remain + 1) * (remain + 1)) % MOD
        + temp3
    )
    score = score % MOD
    memo[cur_N][remain][min_k] = score
    return score


ret = fdp(n, 0, k)
print(ret)
