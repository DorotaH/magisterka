# A - Rotation
line1 = input()
line2 = input()
my_list1 = list(line1)
my_list2 = [i for i in line2]
my_list2.reverse()

if my_list1 == my_list2:
    print('YES')
else:
    print('NO')
 
# print(my_list1, my_list2)
