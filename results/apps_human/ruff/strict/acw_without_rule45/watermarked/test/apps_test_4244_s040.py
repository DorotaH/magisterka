N = int(input())
x_list = list(map(int, input().split()))

P = round(sum(x_list) / N)
ans = sum((i - P) ** 2 for i in x_list)
print(ans)
