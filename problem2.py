def caesar_cipher_numbers(numbers: list) -> list:
    royxat = []

    for raqam in numbers:
        yangi_raqam = ""
        for i in raqam:
            yangi_son = (int(i) + 3) % 10
            yangi_raqam += str(yangi_son)
        royxat.append(yangi_raqam)

    return royxat

numbers = [
    "37412",
    "9999",
    "12345",
    "0000",
    "56789"
]

print(caesar_cipher_numbers(numbers))
