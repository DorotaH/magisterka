A, B, K = map(int, input().split())

i_list = [str(i) for i in range(1, A + 1) if A % i == 0 and B % i == 0]

print(i_list[len(i_list) - K])
