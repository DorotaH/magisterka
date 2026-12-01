
def atc_158a(input_value: str) -> str:
    return "No" if input_value in ["AAA", "BBB"] else "Yes"


input_value = input()
print(atc_158a(input_value))
