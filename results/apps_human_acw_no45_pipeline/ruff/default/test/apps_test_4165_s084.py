# https://atcoder.jp/contests/abc117/tasks/abc117_b
S_list = [input() for _ in range(2)]
N = map(int, S_list[0].split())
L_list = list(map(int, S_list[1].split()))

result = "Yes" if sum(L_list) > 2 * max(L_list) else "No"
print(result)
