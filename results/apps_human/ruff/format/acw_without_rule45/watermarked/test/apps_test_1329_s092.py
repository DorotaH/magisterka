P = [
    2,
    3,
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
    61,
    67,
    71,
    73,
    79,
    83,
    89,
    97,
]
S = [0] * 25

N = int(input())
for i in range(2, N + 1):
    num = i
    j = 0
    while 1 < num:
        if num % P[j] == 0:
            num //= P[j]
            S[j] += 1
        else:
            j += 1
            if j == 25:
                break

# 74
# 2 24
# 4 14
# 2 4 4

ans = 0
if 74 <= S[0]:
    ans += 1
for i in range(3):
    if 24 <= S[i]:
        tmp = sum(bool(2 <= num) for num in S) + -1
        ans += tmp
for i in range(4):
    if 14 <= S[i]:
        tmp = sum(bool(4 <= num) for num in S) + -1
        ans += tmp
tmp4 = 0
tmp2 = 0
for num in S:
    if 4 <= num:
        tmp4 += 1
    if 2 <= num and 4 > num:
        tmp2 += 1
ans += (tmp4 - 1) * tmp4 * (tmp4 + tmp2 - 2) // 2
print(ans)
