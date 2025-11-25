from math import gcd

# Extended Euclidean Algorithm to find modular inverse
def mod_inverse(a, m):
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

# Function to apply CRT
def chinese_remainder_theorem(remainders, moduli):
    M = 1
    for m in moduli:
        M *= m

    result = 0
    for ai, mi in zip(remainders, moduli):
        Mi = M // mi
        inv = mod_inverse(Mi, mi)
        result += ai * Mi * inv
    return result % M, M

# Convert number into residues mod mi
def to_residues(num, moduli):
    return [num % m for m in moduli]

def main():
    print("=== Chinese Remainder Theorem Calculator ===")
    
    # Initialization of moduli 
    moduli = [5, 7, 11]  #Hardcoded
    M = 1
    for m in moduli:
        M *= m
    
    print(f"Using moduli: {moduli}, M = {M}")
    
    while True:
        print("\nMenu:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Quit")
        
        choice = int(input("Enter your choice: "))
        if choice == 5:
            print("Exiting...")
            break
        
        A = int(input("Enter first number A: "))
        B = int(input("Enter second number B: "))
        
        a_res = to_residues(A, moduli)
        b_res = to_residues(B, moduli)
        
        if choice == 1:
            c_res = [(ai + bi) % mi for ai, bi, mi in zip(a_res, b_res, moduli)]
        elif choice == 2:
            c_res = [(ai - bi) % mi for ai, bi, mi in zip(a_res, b_res, moduli)]
        elif choice == 3:
            c_res = [(ai * bi) % mi for ai, bi, mi in zip(a_res, b_res, moduli)]
        elif choice == 4:
            # Division requires modular inverse
            c_res = []
            for ai, bi, mi in zip(a_res, b_res, moduli):
                inv = mod_inverse(bi, mi)
                if inv is None:
                    print(f"Division not possible for modulus {mi}")
                    return
                c_res.append((ai * inv) % mi)
        else:
            print("Invalid choice, try again!")
            continue
        
        # Compute final answer using CRT
        C, M = chinese_remainder_theorem(c_res, moduli)
        
        print(f"\nResidues of A: {a_res}")
        print(f"Residues of B: {b_res}")
        print(f"Result residues: {c_res}")
        print(f"Final result (mod {M}): {C}")

if __name__ == "__main__":
    main()

