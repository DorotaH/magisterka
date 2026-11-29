def atc_131a(input_value: str) -> str:
    return next(
        (
            "Bad"
            for i in range(0, len(input_value) - 1)
            if input_value[i] == input_value[i + 1]
        ),
        "Good",
    )


input_value = input()
print(atc_131a(input_value))
