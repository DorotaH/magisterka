n, t = list(map(int, input().split()))
nearest_t = 200000
ans = 0
for i in range(n):
    s, d = list(map(int, input().split()))
    if t <= s and nearest_t > s:
        nearest_t = s
        ans = i + 1
    elif t > s:
        k = (t - s) // d
        if (t - s) % d:
            k += 1
        cur_t = s + k * d
        if cur_t < nearest_t:
            nearest_t = cur_t
            ans = i + 1
print(ans)
