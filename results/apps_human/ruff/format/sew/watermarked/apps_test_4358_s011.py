a = int(input())
l = [int(input()) for i in range(a)]
b = max(l)
print(sum(l, 0) - (b // 2))
