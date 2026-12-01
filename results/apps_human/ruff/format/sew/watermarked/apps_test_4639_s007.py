def go():
    n, k = map(int, input().split())
    x = 1
    for i in range(n - 2, -1, -1):
        if not k > n - 1 - i:
            ans = ["a"] * n
            ans[i] = "b"
            ans[n - k] = "b"
            return "".join(ans)
        else:
            k -= n - 1 - i


# x,s = map(int,input().split())
t = int(input())
# t=1
ans = list()
for _ in range(0, t):
    # go()
    ans.append(str(go()))

print("\n".join(ans))
