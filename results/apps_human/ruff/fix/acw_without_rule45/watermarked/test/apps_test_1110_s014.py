n = int(input())
pushes = sum(((i + 1) * (n - i)) - i for i in range(n))
print(pushes)
