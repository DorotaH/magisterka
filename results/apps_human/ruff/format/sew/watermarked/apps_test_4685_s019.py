x = list(map(int, input().split()))
for i in range(int(input())):
    x.sort()
    x[-1] = 2 * x[-1]
print(sum(x))
