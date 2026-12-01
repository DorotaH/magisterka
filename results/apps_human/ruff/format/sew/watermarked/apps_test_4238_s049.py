n, ans = list(map(int, input().split())), "Yes"
if sum(n, 0) % 9:
    ans = "No"
print(ans)
