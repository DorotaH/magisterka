display = sorted(list(map(int, input().split())))
K = int(input())

maximum = display[-1]
for _ in range(K):
    maximum = 2 * maximum
# print(maximum)
# print(display[:-1])
# print(sum(display[:-1]))
print(sum(display[:-1]) + maximum)
