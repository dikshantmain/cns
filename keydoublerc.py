# double_keyed_rowcol.py
# Double Row-Column Transposition with numeric permutation keys

import math

def clean(s):
    return "".join(c for c in s.upper() if c.isalpha())

def parse_key_input(keystr, cols):
    # accept "132" or "1 3 2"
    parts = keystr.replace(" ", "")
    if len(parts) != cols:
        raise ValueError("Key length must equal columns.")
    nums = [int(ch) for ch in parts]
    if sorted(nums) != list(range(1, cols+1)):
        raise ValueError("Key must be a permutation of 1..{}".format(cols))
    return [n-1 for n in nums]   # 0-based indices

def keyed_rc_encrypt(pt, key):
    pt = clean(pt)
    cols = len(key)
    rows = math.ceil(len(pt)/cols)
    pad = pt + "X"*(rows*cols - len(pt))
    mat = [pad[i*cols:(i+1)*cols] for i in range(rows)]
    # read columns in key order
    ct = "".join(mat[r][c] for c in key for r in range(rows))
    return ct

def keyed_rc_decrypt(ct, key):
    ct = clean(ct)
    cols = len(key)
    rows = len(ct)//cols
    # fill columns in the order given by key
    mat = [[""]*cols for _ in range(rows)]
    idx = 0
    for c in key:
        for r in range(rows):
            mat[r][c] = ct[idx]
            idx += 1
    pt = "".join(mat[r][c] for r in range(rows) for c in range(cols))
    return pt.rstrip("X")

def double_encrypt(pt, key1, key2):
    return keyed_rc_encrypt(keyed_rc_encrypt(pt, key1), key2)

def double_decrypt(ct, key1, key2):
    return keyed_rc_decrypt(keyed_rc_decrypt(ct, key2), key1)

# ---- Menu ----
while True:
    print("\n1.Encrypt  2.Decrypt  3.Exit")
    choice = input("Choice: ").strip()
    if choice == "1":
        pt = input("Plaintext: ")
        c1 = int(input("Columns for first pass: "))
        k1s = input(f"Key1 (permutation of 1..{c1}, e.g. 132): ")
        c2 = int(input("Columns for second pass: "))
        k2s = input(f"Key2 (permutation of 1..{c2}): ")
        try:
            k1 = parse_key_input(k1s, c1)
            k2 = parse_key_input(k2s, c2)
        except Exception as e:
            print("Error:", e); continue
        print("Ciphertext:", double_encrypt(pt, k1, k2))
    elif choice == "2":
        ct = input("Ciphertext: ")
        c1 = int(input("Columns for first pass (used during encrypt): "))
        k1s = input(f"Key1 (permutation of 1..{c1}): ")
        c2 = int(input("Columns for second pass (used during encrypt): "))
        k2s = input(f"Key2 (permutation of 1..{c2}): ")
        try:
            k1 = parse_key_input(k1s, c1)
            k2 = parse_key_input(k2s, c2)
        except Exception as e:
            print("Error:", e); continue
        print("Plaintext:", double_decrypt(ct, k1, k2))
    elif choice == "3":
        break
    else:
        print("Invalid")
