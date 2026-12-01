A, B, C = map(int, input().split())
Max, K = max(A, B, C), int(input())
Max *= 2**K
print(min((A + B + Max), (A + Max + C), (Max + B + C)))
