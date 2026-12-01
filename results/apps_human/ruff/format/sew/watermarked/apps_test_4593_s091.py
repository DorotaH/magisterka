X = int(input())
ans = [1]
for i in range(2, 1 + X):
    p = 2
    while i**p <= X:
        ans.append(i**p)
        p = p + 1
print(max(ans))
