input_list = [int(i) for i in input().split()]
n = input_list[0]
m = input_list[1]

print(n + m - 1)
for i in range(1, 1 + m):
    print(1, i)
for i in range(2, 1 + n):
    print(i, m)
