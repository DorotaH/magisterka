a = int(input())
b = input().split()
b = [int(j) for j in b]
x = round(sum(b) / a)
y = [(x - b[i]) ** 2 for i in range(a)]
print(sum(y))
