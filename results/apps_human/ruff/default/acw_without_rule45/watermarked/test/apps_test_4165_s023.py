# https://atcoder.jp/contests/abc117/tasks/abc117_b
S_list = [input() for _ in range(2)]
N = list(map(int, S_list[0].split()))
L_list = list(map(int, S_list[1].split()))

L_max = max(L_list)
L_sum = sum(L_list) - L_max
result = "Yes" if 0 < L_sum - L_max else "No"
print(result)
