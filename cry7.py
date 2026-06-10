plain = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cipher = "CIPHERABDFGJKLMNOQSTUVWXYZ"

text = input("Enter Plain Text: ").upper()

cipher_text = ""

for ch in text:
    pos = plain.find(ch)
    if pos != -1:
        cipher_text += cipher[pos]

print("Encrypted Text:", cipher_text)

# Decryption
decrypted_text = ""

for ch in cipher_text:
    pos = cipher.find(ch)
    if pos != -1:
        decrypted_text += plain[pos]

print("Decrypted Text:", decrypted_text)