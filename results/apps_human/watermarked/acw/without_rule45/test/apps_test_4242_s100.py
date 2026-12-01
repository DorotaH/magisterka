A, B, K = list(map(int, input().split()))
count_list = [i for i in range(1, 1 + A) if A % i == 0 and B % i == 0]
print((count_list[-K])) 
