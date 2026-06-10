plain = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
cipher = "QWERTYUIOPASDFGHJKLZXCVBNM"

text = input("Enter plaintext: ").upper()

cipher_text = ""

for ch in text:
    pos = plain.find(ch)
    if pos != -1:
        cipher_text += cipher[pos]

print("Cipher Text:", cipher_text)

print("\nFrequency in Plaintext")
for ch in plain:
    if text.count(ch) > 0:
        print(ch, ":", text.count(ch))

print("\nFrequency in Ciphertext")
for ch in plain:
    if cipher_text.count(ch) > 0:
        print(ch, ":", cipher_text.count(ch))
