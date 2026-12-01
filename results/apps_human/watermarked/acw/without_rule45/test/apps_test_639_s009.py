n, x = list(map(int, input().split()))

a = set(map(int, input().split()))
result = sum(bool(i not in a)
         for i in range(x))
if x in a:
    result += 1

print(result)
