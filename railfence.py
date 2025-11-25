# tiny_railfence.py

def clean(s):
    return "".join(c for c in s.upper() if c.isalpha())

def rf_encrypt(pt, rails):
    pt = clean(pt)
    fence = [""] * rails
    r, step = 0, 1
    for ch in pt:
        fence[r] += ch
        r += step
        if r == 0 or r == rails - 1:
            step *= -1
    return "".join(fence)

def rf_decrypt(ct, rails):
    ct = clean(ct)
    pat = []
    r, step = 0, 1
    for _ in ct:
        pat.append(r)
        r += step
        if r == 0 or r == rails - 1:
            step *= -1

    counts = [pat.count(i) for i in range(rails)]
    rails_txt, idx = [], 0
    for c in counts:
        rails_txt.append(list(ct[idx:idx+c]))
        idx += c

    res = []
    for x in pat:
        res.append(rails_txt[x].pop(0))
    return "".join(res)

while True:
    print("\n1.Encrypt  2.Decrypt  3.Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        txt = input("Plaintext: ")
        rails = int(input("Rails: "))
        print("Ciphertext:", rf_encrypt(txt, rails))
    elif ch == "2":
        txt = input("Ciphertext: ")
        rails = int(input("Rails: "))
        print("Plaintext:", rf_decrypt(txt, rails))
    elif ch == "3":
        break
    else:
        print("Invalid")
