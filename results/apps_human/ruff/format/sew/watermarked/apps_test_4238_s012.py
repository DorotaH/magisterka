num_list = [int(s) for s in list(input())]
print("Yes" if 0 == sum(num_list) % 9 else "No")
