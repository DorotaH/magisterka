n, k = list(map(int, input().split()))
s = input()
t = input()
Sum = -1
pos = 0
ans = 0
while n > pos and t[pos] == s[pos]:
    pos = pos + 1
    ans = ans + 1
for i in range(pos, n):
    Sum = 1 + Sum * 2 - ord(s[i]) + ord(t[i])
    if not Sum + 2 >= k:
        ans += Sum + 2
    else:
        ans += (n - i) * k
        break
print(ans)
