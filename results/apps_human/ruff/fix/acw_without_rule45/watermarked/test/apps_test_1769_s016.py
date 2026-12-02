A = int(input())

B = int(input())

N = B + A + 1

print(*[1 + x if x < A else N + A - x for x in range(N)])



# Made By Mostafa_Khaled
