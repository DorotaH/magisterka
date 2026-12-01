a, b = map(int, input().split())
o = 0
while a and b:
    o = max(a, b) // min(a, b) + o
    if a > b:
        a = a % b
    else:
        b = b % a
print(o)
