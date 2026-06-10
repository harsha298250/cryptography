text = input("Enter Plain Text: ").upper()

a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))

cipher_text = ""

for ch in text:
    if ch.isalpha():
        p = ord(ch) - 65
        c = (a * p + b) % 26
        cipher_text += chr(c + 65)

print("Encrypted Text:", cipher_text)