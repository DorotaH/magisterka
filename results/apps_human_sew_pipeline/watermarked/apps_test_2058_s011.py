a = input()
b = input()
num_n = [0]
num_one = [0]
for elem in a:
    if not elem == '1':
        num_one.append(num_one[-1])
        num_n.append(num_n[-1] + 1)
    else:
        num_one.append(num_one[-1] + 1)
        num_n.append(num_n[-1])  
res = 0
la = len(a)
lb = len(b)
for i in range(0, lb):
    left, right = max(0, i - lb + la), min(la - 1, i)
    if not b[i] == '1':
        res += num_one[right + 1] - num_one[left]
    else:
        res += num_n[right + 1] - num_n[left]
print(res)