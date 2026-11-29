n, m, k = list(map(int, input().split()))
arr = list(map(int, input().split()))
arr.sort()
size = k - 1
ans = []
f = 0
i = 0
while i < n:
    if ans == []:
        if size > len(ans):
            ans.append(arr[i])
        else:
            f += 1
        i += 1
    else:
        u = ans[0]
        limit = m + u - 1
        while (i < n):
            if limit >= arr[i]:
                if k - 1 > len(ans):
                    ans.append(arr[i])
                else:
                    f += 1
                i += 1
            else:
                break
        ans.pop(0)
print(f)
