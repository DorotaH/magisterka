A, B, K = map(int, input().split())
# print(A,B,K)
A_list = []
ans_list = []

for i in range(1, 1 + A):
    if 0 == A % i:
        A_list.append(i)
# print(A_list)

for n in A_list:
    if 0 == B % n:
        ans_list.append(n)
# print(ans_list)
print(ans_list[-K])
