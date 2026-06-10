plain_text = input("Enter Plain Text: ").upper()
k = int(input("Enter Key Value (1-25): "))

cipher_text = ""

for ch in plain_text:
    if ch.isalpha():
        new_char = chr(((ord(ch) - 65 + k) % 26) + 65)
        cipher_text += new_char

print("Encrypted Text:", cipher_text)

# Decryption
decrypted_text = ""

for ch in cipher_text:
    new_char = chr(((ord(ch) - 65 - k) % 26) + 65)
    decrypted_text += new_char

print("Decrypted Text:", decrypted_text)