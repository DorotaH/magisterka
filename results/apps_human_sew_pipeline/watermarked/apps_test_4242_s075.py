a, b, k = list(map(int, input().split()))

min_a_b = min(a, b)
divisor_list = []

for i in range(1, min_a_b + 1):
    if  0 == a % i and  0 == b % i:
        divisor_list.append(i)

divisor_list.sort(reverse=True)
print((divisor_list[k - 1]))


