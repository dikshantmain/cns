# tiny_rowcolumn.py

import math

def clean(s):
    return "".join(c for c in s.upper() if c.isalpha())

def rc_encrypt(pt, cols):
    pt = clean(pt)
    rows = math.ceil(len(pt) / cols)
    pad = pt + "X" * (rows*cols - len(pt))
    mat = [pad[i*cols:(i+1)*cols] for i in range(rows)]
    return "".join(mat[r][c] for c in range(cols) for r in range(rows))

def rc_decrypt(ct, cols):
    ct = clean(ct)
    rows = len(ct) // cols
    # Fill column-wise
    mat = [[""] * cols for _ in range(rows)]
    idx = 0
    for c in range(cols):
        for r in range(rows):
            mat[r][c] = ct[idx]
            idx += 1
    # Read row-wise
    pt = "".join(mat[r][c] for r in range(rows) for c in range(cols))
    return pt.rstrip("X")     # remove padding

while True:
    print("\n1.Encrypt  2.Decrypt  3.Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        txt = input("Plaintext: ")
        cols = int(input("Columns: "))
        print("Ciphertext:", rc_encrypt(txt, cols))
    elif ch == "2":
        txt = input("Ciphertext: ")
        cols = int(input("Columns: "))
        print("Plaintext:", rc_decrypt(txt, cols))
    elif ch == "3":
        break
    else:
        print("Invalid")
