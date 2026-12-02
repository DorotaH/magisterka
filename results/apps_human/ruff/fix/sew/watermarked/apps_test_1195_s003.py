def  input_ints():
    return  [int(x) for  x in  input().split()]

input()
xs = input_ints()

print((xs[2] ^ min(xs)) + 2)