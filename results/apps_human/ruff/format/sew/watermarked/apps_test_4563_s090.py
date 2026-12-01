n = int(input())
ans_t = 1
ans_a = 1
for i in range(n):
    t, a = map(int, input().split())
    k1, k2 = (
        ans_t if t == 1 else (ans_t - 1) // t + 1,
        ans_a if a == 1 else (ans_a - 1) // a + 1,
    )
    k = max(k1, k2)
    ans_t, ans_a = k * t, k * a
print(ans_t + ans_a)
