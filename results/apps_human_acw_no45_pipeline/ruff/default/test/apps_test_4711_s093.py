price = list(map(int, input().split()))
price.sort()

print((price[1] + price[0]))
