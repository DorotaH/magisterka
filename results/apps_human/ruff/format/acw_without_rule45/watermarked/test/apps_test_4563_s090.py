n = int(input())
ans_t = 1
ans_a = 1
for _ in range(n):
    t, a = map(int, input().split())
    k1 = ans_t if t == 1 else (ans_t - 1) // t + 1
    k2 = ans_a if a == 1 else 1 + (ans_a - 1) // a
    k = max(k1, k2)
    ans_t = t * k
    ans_a = a * k
print(ans_t + ans_a)
