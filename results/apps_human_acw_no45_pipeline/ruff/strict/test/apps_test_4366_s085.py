S_list = list(map(int, input().split()))
ans = S_list[0] + S_list[1]
result = ans if 24 > ans else ans - 24
print(result)
