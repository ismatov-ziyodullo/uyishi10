def check_anagram(soz1: str, soz2: str) -> bool:
    soz1 = soz1.lower().replace(" ", "")
    soz2 = soz2.lower().replace(" ", "")

    if len(soz1) != len(soz2):
        return False

    return sorted(soz1) == sorted(soz2)

soz1 = input("Birinchi so'zni kiriting: ")
soz2 = input("Ikkinchi so'zni kiriting: ")

print(check_anagram(soz1, soz2))
