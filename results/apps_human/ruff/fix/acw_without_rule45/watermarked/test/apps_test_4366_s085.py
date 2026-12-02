S_list = list(map(int, input().split()))
ans = S_list[0] + S_list[1]
result = ans if ans < 24 else ans - 24
print(result)
