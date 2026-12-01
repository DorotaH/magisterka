A, B, K = map(int, input().split())

min_AB = min(A, B)

common_list = [i for i in range(1, min_AB + 1) if A % i == 0 and B % i == 0]
common_list.sort(reverse=True)
print(common_list[K - 1])
