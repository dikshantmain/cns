# tiny_vigenere.py -- small menu-driven polyalphabetic (Vigenere) cipher

AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def norm_key(key, text):
    k = [c.upper() for c in key if c.isalpha()]
    if not k: return []
    out=[]
    j=0
    for ch in text:
        if ch.isalpha():
            out.append(k[j % len(k)])
            j+=1
        else:
            out.append(None)
    return out

def shift(ch, kch, enc=True):
    base = "A" if ch.isupper() else "a"
    p = ord(ch) - ord(base)
    s = ord(kch) - ord("A")
    v = (p + s) % 26 if enc else (p - s) % 26
    return chr(v + ord(base))

def transform(text, key, enc=True):
    kstream = norm_key(key, text)
    out=[]
    for ch, kch in zip(text, kstream):
        if ch.isalpha():
            out.append(shift(ch, kch, enc))
        else:
            out.append(ch)
    return "".join(out)

def menu():
    key = "KEY"
    while True:
        print("\n1:Set key  2:Encrypt  3:Decrypt  4:Exit")
        c = input("Choice: ").strip()
        if c=="1":
            k = input("Key (letters only): ").strip()
            if any(ch.isalpha() for ch in k): key = k
            else: print("Invalid key, keeping old.")
        elif c=="2":
            pt = input("Plaintext: ")
            print("Ciphertext:", transform(pt, key, True))
        elif c=="3":
            ct = input("Ciphertext: ")
            print("Plaintext:", transform(ct, key, False))
        elif c=="4":
            break
        else:
            print("Invalid")

if __name__=="__main__":
    menu()
