A, B, K = map(int, input().split())

common_list = []
min_AB = min(A, B)

for i in range(1, min_AB + 1):
    if  0 == A % i and  0 == B % i:
        common_list.append(i)

common_list.sort(reverse=True)
print(common_list[K - 1])