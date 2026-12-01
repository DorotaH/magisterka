X = int(input())
ans = []
for i in range(1, 1 + X):
    A, p = 0, 2
    if not i == 1:
        while True:
            A = i**p
            if A <= X:
                ans.append(A)
                p += 1
            else:
                break
    else:
        ans.append(1)
print(max(ans))
