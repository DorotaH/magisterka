n = int(input())
result = sum(i * (n - i) for i in range(1, n))
result += n
print(result)
