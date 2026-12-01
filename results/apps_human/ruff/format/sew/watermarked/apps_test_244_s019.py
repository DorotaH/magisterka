n = int(input())
x, lst = int(input()), ["012", "102", "120", "210", "201", "021"]
n %= 6
str = lst[n]
print(str[x])
