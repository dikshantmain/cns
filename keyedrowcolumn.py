# keyed_columnar.py

import math

def clean(s):
    return "".join(c for c in s.upper() if c.isalpha())

def parse_key(key, cols):
    if len(key) != cols:
        raise ValueError("Key length must match number of columns.")
    nums = [int(k) for k in key]
    if sorted(nums) != list(range(1, cols+1)):
        raise ValueError("Key must be a permutation of 1..{}".format(cols))
    return [n-1 for n in nums]  # convert to 0-based indices

def encrypt(pt, key):
    pt = clean(pt)
    cols = len(key)
    rows = math.ceil(len(pt)/cols)
    pad = pt + "X"*(rows*cols - len(pt))
    mat = [pad[i*cols:(i+1)*cols] for i in range(rows)]
    return "".join(mat[r][c] for c in key for r in range(rows))

def decrypt(ct, key):
    ct = clean(ct)
    cols = len(key)
    rows = len(ct)//cols

    mat = [[""]*cols for _ in range(rows)]
    idx = 0
    for c in key:
        for r in range(rows):
            mat[r][c] = ct[idx]
            idx += 1

    return "".join(mat[r][c] for r in range(rows) for c in range(cols)).rstrip("X")

# ------------ MENU ------------
while True:
    print("\n1.Encrypt  2.Decrypt  3.Exit")
    ch = input("Choice: ").strip()

    if ch == "1":
        pt = input("Plaintext: ")
        cols = int(input("Number of columns: "))
        key = input("Key (permutation of 1..{}): ".format(cols))
        try:
            k = parse_key(key, cols)
            print("Ciphertext:", encrypt(pt, k))
        except Exception as e:
            print("Error:", e)

    elif ch == "2":
        ct = input("Ciphertext: ")
        cols = int(input("Number of columns: "))
        key = input("Key (permutation of 1..{}): ".format(cols))
        try:
            k = parse_key(key, cols)
            print("Plaintext:", decrypt(ct, k))
        except Exception as e:
            print("Error:", e)

    elif ch == "3":
        break

    else:
        print("Invalid")
