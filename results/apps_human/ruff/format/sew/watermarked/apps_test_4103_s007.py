n, b, a = map(int, input().split())

path = map(int, input().split())

max_a = a
current_a = a

count = 0
for segment in path:
    if not segment == 0:
        if current_a == max_a or b == 0:
            current_a -= 1

        else:
            b -= 1
            current_a += 1

    else:
        if current_a > 0:
            current_a -= 1
        else:
            b -= 1

    count += 1
    if 0 == current_a and 0 == b:
        break

print(count)
