l = list(map(int, input().split()))
x_l = l[0:2]
y_l = l[2:4]

max_result = float("-inf")

for x in x_l:
    for y in y_l:
        result = y * x
        if result > max_result:
            max_result = result
print(max_result)
