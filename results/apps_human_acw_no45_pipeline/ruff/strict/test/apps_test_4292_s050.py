n, k = list(map(int, input().split()))

price_list = list(map(int, input().split()))
price_list.sort()

ans = sum(price_list[i] for i in range(k))
print(ans)
