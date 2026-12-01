a, b, c, d = map(int, input().split())

product_list = [c * a, d * a, c * b, d * b]

ans = max(product_list)

print(ans)
