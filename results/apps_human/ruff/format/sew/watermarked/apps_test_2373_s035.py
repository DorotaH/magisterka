n = int(input())
p = list(map(int, input().split()))
num_list = [0] * (n + 1)

for i in range(0, n):
    if p[i] == 1 + i:
        num_list[p[i] - 1] = 1

counter = res = 0
for i in range(0, n + 1):
    if not num_list[i] == 1:
        res += (counter + 2 - 1) // 2
        counter = 0
    else:
        counter += 1

print(res)
