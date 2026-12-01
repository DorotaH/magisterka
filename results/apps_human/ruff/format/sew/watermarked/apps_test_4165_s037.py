n, l_list = int(input()), [int(i) for i in input().split()]

if not max(l_list) < sum(l_list) - max(l_list):
    print("No")

else:
    print("Yes")
