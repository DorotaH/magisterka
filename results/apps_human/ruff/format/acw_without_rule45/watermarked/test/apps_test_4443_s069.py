import string

C = input()
alpha = string.ascii_lowercase
print(alpha[1 + alpha.index(C)])
