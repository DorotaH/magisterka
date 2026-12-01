n, a = int(input()), list(map(int, input().split()))
a = [ai - 1 for ai in a]
a[n:n] = [n - 1]

dp, ans = [0] * n, 0
i = n - 2

nmax = 2**17
tree = [[0, 0]] * 2 * nmax
# Build Segment tree
j = 0
while j < n:
    tree[nmax + j] = [a[j], j]
    j = j + 1
j = nmax - 1
while j > 0:
    tree[j] = max(tree[2 * j], tree[1 + j * 2])
    j = j - 1


# get max of a interval [left, right]
def get(left, right):
    ans = [-1, -1]
    left += nmax
    right = right + nmax + 1
    while right > left:
        if left & 1:
            ans = max(ans, tree[left])
            left += 1
        if right & 1:
            right -= 1
            ans = max(ans, tree[right])
        left = left // 2
        right = right // 2
    return ans[1]


while i >= 0:
    m = get(1 + i, a[i])
    dp[i] = dp[m] - (a[i] - m) + n - i - 1
    ans += dp[i]
    i = i - 1

print(ans)
