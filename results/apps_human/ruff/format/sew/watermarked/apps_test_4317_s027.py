A, B = map(int, input().split())

AB_add, AB_sub = A + B, A - B
AB_mul = B * A

AB_list = [AB_add, AB_sub, AB_mul]

print(max(AB_list))
