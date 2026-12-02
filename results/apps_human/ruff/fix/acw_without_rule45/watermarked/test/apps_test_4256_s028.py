S_list = list(map(int, input().split()))
a, b, c = S_list
bell = int(b / a)
result = min(bell, c)
print(result)
