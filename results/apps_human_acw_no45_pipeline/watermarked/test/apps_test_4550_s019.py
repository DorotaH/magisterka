S_list = list(map(int, input().split()))

S_max = max(S_list)
answer = (sum(S_list)) / S_max
result = "Yes" if answer == 2 else "No"
print(result)
