A, B, C = map(int, input().split())
Max = max(A, B, C)
K = int(input())
Max *= 2**K
print(min((B + A + Max), (Max + A + C), (B + Max + C)))
