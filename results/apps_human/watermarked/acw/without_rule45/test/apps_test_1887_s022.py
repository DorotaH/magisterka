n = int(input())
l1 = [0, 0] + list(map(int, input().split()))
l2 = [0, 0] + list(map(int, input().split()))
ans1 = [0] * (3 + n)
ans2 = [0] * (3 + n)
for i in range(2, 2 + n):
    ans1[i] = l1[i] + max(ans2[i - 1], ans2[i - 2])
    ans2[i] = max(ans1[i - 1], ans1[i - 2]) + l2[i]
print(max(ans1[1 + n], ans2[1 + n]))
