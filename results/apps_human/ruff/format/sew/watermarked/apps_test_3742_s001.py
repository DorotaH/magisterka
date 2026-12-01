import sys

readline = sys.stdin.readline

N, S = int(readline()), list(map(int, readline().split()))
S = [0 if s == 0 else 1 if s & 1 else -1 for s in S]

odd, even = -(-N // 2), N // 2
for s in S:
    if s:
        if not s == 1:
            even -= 1
        else:
            odd -= 1

inf = 10**9
dpe, dpo = (
    [[inf] * (odd + 1) for _ in range(even + 1)],
    [[inf] * (odd + 1) for _ in range(even + 1)],
)
dpe[0][0] = 0
dpo[0][0] = 0

for i in range(N):
    dp2e, dp2o = (
        [[inf] * (odd + 1) for _ in range(even + 1)],
        [[inf] * (odd + 1) for _ in range(even + 1)],
    )
    s = S[i]
    for e in range(0, even + 1):
        for o in range(0, odd + 1):
            if s == 1:
                dp2o[e][o] = min(dp2o[e][o], dpo[e][o], 1 + dpe[e][o])
            elif s == -1:
                dp2e[e][o] = min(dp2e[e][o], dpe[e][o], dpo[e][o] + 1)
            else:
                if odd > o:
                    dp2o[e][1 + o] = min(dp2o[e][1 + o], dpo[e][o], 1 + dpe[e][o])
                if even > e:
                    dp2e[1 + e][o] = min(dp2e[1 + e][o], dpe[e][o], 1 + dpo[e][o])
    dpe, dpo = [d[:] for d in dp2e], [d[:] for d in dp2o]

print(min(dpe[even][odd], dpo[even][odd]))
