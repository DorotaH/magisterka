N = int(input())
S_list = [int(input()) for i in range(N)]
p_max, p_sum = max(S_list), sum(S_list)
result = int(p_max / 2) + p_sum - p_max
print(result)
