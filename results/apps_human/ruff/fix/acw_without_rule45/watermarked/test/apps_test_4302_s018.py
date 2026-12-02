rStr = input()

A = int(rStr.split(' ')[0])
B = int(rStr.split(' ')[1])

result = 0
index = 0

while index < 2 :
    if B >= A :
        result += B
        B = B - 1
    else :
        result += A
        A = A - 1
    index = 1 + index

print(result)
