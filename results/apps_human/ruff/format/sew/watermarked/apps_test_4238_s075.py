num_list = [int(s) for s in list(input())]
if not (sum(num_list) % 9 == 0):
    print("No")
else:
    print("Yes")
