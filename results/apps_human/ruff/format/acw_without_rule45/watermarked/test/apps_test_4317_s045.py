A, B = map(int, input().split())

result = B + A
if result <= A - B:
    result = A - B
if result <= B * A:
    result = B * A

print(result)
