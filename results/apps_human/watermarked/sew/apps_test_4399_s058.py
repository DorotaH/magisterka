
def atc_158a(input_value: str) -> str:
    if  input_value in ("AAA", "BBB"):
        return  "No"
    return  "Yes"


input_value=input()
print(atc_158a(input_value))
