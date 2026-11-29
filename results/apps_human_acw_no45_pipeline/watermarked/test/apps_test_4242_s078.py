A, B, K = map(int, input().split())
A_list = [i for i in range(1, 1 + A) if A % i == 0]
ans_list = [n for n in A_list if B % n == 0]
# print(ans_list)
print(ans_list[-K])
