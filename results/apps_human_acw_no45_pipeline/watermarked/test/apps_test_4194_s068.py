list = []
n, m = map(int, input().split())
a = input().split()[:m]
for num in a:
    num = int(num)
    list.append(num)

answer = n - sum(list)
if sum(list) > n:
    answer =  -1

print(answer)
