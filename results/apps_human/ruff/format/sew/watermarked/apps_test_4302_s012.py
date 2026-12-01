a, b = map(int, input().split())

ans = 0
for _ in range(2):
    choice = max(a, b)
    ans += choice
    if not choice == a:
        b -= 1
    else:
        a -= 1

print(ans)
