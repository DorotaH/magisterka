A, B, C = map(int, input().split())

list = [B + A, B + C, C + A]
new_list = sorted(list)

print(new_list[0])
