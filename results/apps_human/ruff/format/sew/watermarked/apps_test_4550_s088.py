a, b, c = map(int, input().split())

li, ans = sorted([a, b, c]), "No"
if sum(li[:2], 0) == li[2]:
    ans = "Yes"
print(ans)
