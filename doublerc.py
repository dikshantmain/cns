# double_rowcol_verbose.py

import math

def clean(s):
    return "".join(c for c in s.upper() if c.isalpha())

def make_matrix(text, cols):
    rows = math.ceil(len(text)/cols)
    pad = text + "X"*(rows*cols - len(text))
    mat = [pad[i*cols:(i+1)*cols] for i in range(rows)]
    return mat

def print_matrix(mat):
    for row in mat:
        print(" ".join(row))

def rc_encrypt(pt, cols):
    pt = clean(pt)
    mat = make_matrix(pt, cols)
    ct = "".join(mat[r][c] for c in range(len(mat[0])) for r in range(len(mat)))
    return ct, mat

def rc_decrypt(ct, cols):
    ct = clean(ct)
    rows = len(ct)//cols
    mat = [[""]*cols for _ in range(rows)]
    idx = 0
    for c in range(cols):
        for r in range(rows):
            mat[r][c] = ct[idx]
            idx += 1
    pt = "".join("".join(row) for row in mat).rstrip("X")
    return pt, mat

# ---------------- MENU ----------------
while True:
    print("\n1.Encrypt  2.Decrypt  3.Exit")
    ch = input("Choice: ")

    if ch == "1":
        pt = input("Plaintext: ")
        cols = int(input("Columns: "))

        print("\n--- FIRST TRANSPOSITION ---")
        ct1, mat1 = rc_encrypt(pt, cols)
        print("Matrix:")
        print_matrix(mat1)
        print("Ciphertext-1:", ct1)

        print("\n--- SECOND TRANSPOSITION ---")
        ct2, mat2 = rc_encrypt(ct1, cols)
        print("Matrix:")
        print_matrix(mat2)
        print("Final Ciphertext:", ct2)

    elif ch == "2":
        ct = input("Ciphertext: ")
        cols = int(input("Columns: "))

        print("\n--- FIRST DECRYPTION ---")
        pt1, mat1 = rc_decrypt(ct, cols)
        print("Matrix:")
        print_matrix(mat1)
        print("Plaintext-1:", pt1)

        print("\n--- SECOND DECRYPTION ---")
        pt2, mat2 = rc_decrypt(pt1, cols)
        print("Matrix:")
        print_matrix(mat2)
        print("Final Plaintext:", pt2)

    elif ch == "3":
        break

    else:
        print("Invalid choice.")

















#no matrix
# double_rowcol_nomatrix.py

import math

def clean(s):
    return "".join(c for c in s.upper() if c.isalpha())

def rc_encrypt(pt, cols):
    pt = clean(pt)
    rows = math.ceil(len(pt)/cols)
    pad = pt + "X"*(rows*cols - len(pt))
    mat = [pad[i*cols:(i+1)*cols] for i in range(rows)]
    return "".join(mat[r][c] for c in range(cols) for r in range(rows))

def rc_decrypt(ct, cols):
    ct = clean(ct)
    rows = len(ct)//cols
    mat = [[""]*cols for _ in range(rows)]
    idx = 0
    for c in range(cols):
        for r in range(rows):
            mat[r][c] = ct[idx]
            idx += 1
    return "".join("".join(row) for row in mat).rstrip("X")

while True:
    print("\n1.Encrypt  2.Decrypt  3.Exit")
    ch = input("Choice: ")

    if ch == "1":
        pt = input("Plaintext: ")
        cols = int(input("Columns: "))

        ct1 = rc_encrypt(pt, cols)
        print("Ciphertext-1:", ct1)

        ct2 = rc_encrypt(ct1, cols)
        print("Final Ciphertext:", ct2)

    elif ch == "2":
        ct = input("Ciphertext: ")
        cols = int(input("Columns: "))

        pt1 = rc_decrypt(ct, cols)
        print("Plaintext-1:", pt1)

        pt2 = rc_decrypt(pt1, cols)
        print("Final Plaintext:", pt2)

    elif ch == "3":
        break

    else:
        print("Invalid choice.")
