a, b, c = map(int, input().split())
ans = 'NO'
for num in range(1, 1 + b):
    if (a * num) % b == c:
        ans = 'YES'
        break
    else:
        pass
print(ans)
