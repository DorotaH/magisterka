n, k = list(map(int, input().split()))
s = input()
t = input()
Sum = -1
pos = 0
ans = 0
while pos < n and s[pos] == t[pos]:
    pos += 1
    ans += 1
for i in range(pos, n):
    Sum = 2 * Sum + 1 - ord(s[i]) + ord(t[i])
    if 2 + Sum >= k:
        ans += k * (n - i)
        break
    else:
        ans += 2 + Sum
print(ans)

