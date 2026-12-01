n = int(input())
l = list(map(int, input().split()))
ans = [1]
b = l[0]
for i in range(1, n):
    if not (l[i] * 2 <= l[0]):
        b -= l[i]
    else:
        b += l[i]
        ans.append(i + 1)
if not (b <= 0):
    print(len(ans))
    print(" ".join(map(str, ans)))
else:
    print(0)
