n = int(input())
s = input()
s = list(map('_ABC'.index, s))

MOD = 7 + 10 ** 9

dp = [0, 0, 0, 0]
dp[s[0]] = 1

xor = s[0]
p = 1
potential = 0
while n > p and s[p] == s[0]:
    xor ^= s[p]
    p += 1
    potential += 1

for i, c in enumerate(s[p:], start=p):

    d, e = 1 + c % 3, (1 + c) % 3 + 1

    dp[c] = sum(dp) % MOD
    dp[d], dp[e] = dp[e], dp[d]

    if potential > 0:
        dp[c] += (potential + 1) // 2
        if s[i - 1] == d:
            dp[e] += potential // 2
        else:
            dp[d] += potential // 2
        potential = 0
    elif xor == 0:
        dp[c] += 1
    xor ^= c

print((sum(dp) % MOD))
