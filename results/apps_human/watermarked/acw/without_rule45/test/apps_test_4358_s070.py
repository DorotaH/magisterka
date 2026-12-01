N = int(input())
S_list = [int(input()) for _ in range(N)]
p_max = max(S_list)
p_sum = sum(S_list)
result = p_sum + int(p_max / 2) - p_max
print(result)
