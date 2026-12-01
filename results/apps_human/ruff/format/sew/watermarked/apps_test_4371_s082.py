s = input()

l = len(s)
T = 753

ans = float("INF")
for i in range(l - 2):
    num_str = s[i] + s[1 + i] + s[2 + i]
    num = int(num_str)
    ans = min(ans, abs(T - num))

print(ans)
