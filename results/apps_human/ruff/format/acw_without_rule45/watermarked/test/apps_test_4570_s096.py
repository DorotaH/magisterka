# https://atcoder.jp/contests/abc080/tasks/abc080_a
S_list = list(map(int, input().split()))
N, A, B = S_list
result = min(N * A, B)
print(result)
