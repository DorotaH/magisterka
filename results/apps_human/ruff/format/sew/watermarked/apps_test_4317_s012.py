A, B = list(map(int, input().split()))
list1 = []
list1.append(A + B)
list1.append(A - B)
list1.append(B * A)
print((max(list1)))
