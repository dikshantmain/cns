# tiny_hill.py – 2x2 Hill Cipher (menu driven)

MOD = 26
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def modinv(a):
    for x in range(26):
        if (a*x) % 26 == 1:
            return x
    return None

def det2(k):
    return (k[0][0]*k[1][1] - k[0][1]*k[1][0]) % MOD

def inv2(k):
    d = det2(k)
    inv_d = modinv(d)
    if inv_d is None:
        return None
    return [
        [( k[1][1]*inv_d)%26, (-k[0][1]*inv_d)%26],
        [(-k[1][0]*inv_d)%26, ( k[0][0]*inv_d)%26]
    ]

def to_nums(s):
    return [A.index(c) for c in s]

def to_text(v):
    return "".join(A[x%26] for x in v)

def encrypt(pt, k):
    pt = "".join(c for c in pt.upper() if c.isalpha())
    if len(pt)%2: pt += "X"
    out=""
    for i in range(0,len(pt),2):
        p = to_nums(pt[i:i+2])
        c0 = (k[0][0]*p[0] + k[0][1]*p[1])%26
        c1 = (k[1][0]*p[0] + k[1][1]*p[1])%26
        out += to_text([c0,c1])
    return out

def decrypt(ct, k):
    ct = "".join(c for c in ct.upper() if c.isalpha())
    invk = inv2(k)
    if invk is None: return "Key not invertible!"
    out=""
    for i in range(0,len(ct),2):
        c = to_nums(ct[i:i+2])
        p0 = (invk[0][0]*c[0] + invk[0][1]*c[1])%26
        p1 = (invk[1][0]*c[0] + invk[1][1]*c[1])%26
        out += to_text([p0,p1])
    return out

def menu():
    k = [[3,3],[2,5]]  # default invertible key
    while True:
        print("\n1:Set key  2:Encrypt  3:Decrypt  4:Exit")
        ch = input("Choice: ")
        if ch=="1":
            a,b,c,d = map(int,input("Enter 4 key numbers (a b c d): ").split())
            k = [[a,b],[c,d]]
            if inv2(k) is None:
                print("Key NOT invertible, use another!")
        elif ch=="2":
            pt = input("Plaintext: ")
            print("Ciphertext:", encrypt(pt,k))
        elif ch=="3":
            ct = input("Ciphertext: ")
            print("Plaintext:", decrypt(ct,k))
        elif ch=="4":
            break
        else:
            print("Invalid!")

menu()
