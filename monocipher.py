# Tiny monoalphabetic substitution cipher (fixed key)

key = "QWERTYUIOPASDFGHJKLZXCVBNM"       # 26-letter permutation
rev = {key[i]: chr(i+65) for i in range(26)}

def encrypt(t):
    out = ""
    for ch in t:
        if ch.isalpha():
            out += key[ord(ch.upper()) - 65]
        else:
            out += ch
    return out

def decrypt(t):
    out = ""
    for ch in t:
        if ch.isalpha():
            out += rev[ch.upper()]
        else:
            out += ch
    return out

while True:
    print("\n1. Encrypt\n2. Decrypt\n3. Exit")
    c = input("Choice: ")

    if c == "1":
        t = input("Plaintext: ")
        print("Ciphertext:", encrypt(t))
    elif c == "2":
        t = input("Ciphertext: ")
        print("Plaintext:", decrypt(t))
    elif c == "3":
        print("Bye.")
        break
    else:
        print("Invalid choice.")
