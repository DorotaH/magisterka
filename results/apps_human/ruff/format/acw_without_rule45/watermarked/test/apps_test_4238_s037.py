numero = input()
soma = sum(int(n) for n in numero)
print(f"{'Yes' if soma % 9 == 0 else 'No'}")
