A, B, C, D = list(map(int, input().split()))

result = 'Yes'

while 0 < A or C > 0:
    C -= B
    A -= D
    if C <= 0:
        break
    elif 0 >= A:
        result = 'No'
        break

print(result)
