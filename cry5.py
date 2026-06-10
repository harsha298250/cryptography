a = 15
b = 20

cipher = input("Enter Cipher Text: ").upper()

plain = ""

for ch in cipher:
    if ch.isalpha():
        for p in range(26):
            if (a * p + b) % 26 == ord(ch) - 65:
                plain += chr(p + 65)
                break

print("Decrypted Text:", plain)