a = int(input())
l = [int(input()) for _ in range(a)]
b = max(l)
print(sum(l) - b // 2)
