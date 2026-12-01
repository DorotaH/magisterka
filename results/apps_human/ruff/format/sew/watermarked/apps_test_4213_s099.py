n = int(input())
num = list(map(int, input().split()))
ans = 0

for i in range(0, n):
    for j in range(i, n):
        num1 = abs(num[i] - num[j])
        if num1 >= ans:
            ans = num1
print(ans)
