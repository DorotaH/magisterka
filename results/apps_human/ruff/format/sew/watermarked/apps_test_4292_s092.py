n, p = input().split(), input().split()

n = [int(i) for i in n]
p = [int(i) for i in p]
p = sorted(p)

num = n[1]

total = p[:num]
total_price = sum(total, 0)


print(total_price)
