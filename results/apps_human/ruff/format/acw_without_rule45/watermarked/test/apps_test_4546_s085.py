S_list = list(map(int, input().split()))

result = "YES" if S_list[1] - S_list[0] == S_list[2] - S_list[1] else "NO"
print(result)
