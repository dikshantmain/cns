def basic_euclidean_gcd(a, b):
    print("\nBasic Euclidean Algorithm (Tabular Method) for GCD")
    print(f"{'q':>5} {'r1':>5} {'r2':>5} {'r':>5}")
    r1, r2 = max(a, b), min(a, b)

    while r2 != 0:
        q = r1 // r2
        r = r1 % r2
        print(f"{q:5} {r1:5} {r2:5} {r:5}")
        r1, r2 = r2, r

    print(f"GCD is {r1}\n")
    return r1

def extended_euclidean_gcd_st(a, b):
    print("\nExtended Euclidean Algorithm (Tabular Method) for GCD and (s,t)")
    print(f"{'q':>5} {'r1':>5} {'r2':>5} {'r':>5} {'s1':>5} {'s2':>5} {'s':>5} {'t1':>5} {'t2':>5} {'t':>5}")
    r1, r2 = max(a, b), min(a, b)
    s1, s2 = 1, 0
    t1, t2 = 0, 1

    while r2 != 0:
        q = r1 // r2
        r = r1 % r2
        s = s1 - s2 * q
        t = t1 - t2 * q
        print(f"{q:5} {r1:5} {r2:5} {r:5} {s1:5} {s2:5} {s:5} {t1:5} {t2:5} {t:5}")

        r1, r2 = r2, r
        s1, s2 = s2, s
        t1, t2 = t2, t

    print(f"GCD is {r1}, s = {s1}, t = {t1}\n")
    return r1, s1, t1

def euclidean_gcd_mi(a, b):
    print("\nEuclidean Algorithm (Tabular Method) for GCD and Multiplicative Inverse (MI)")
    print(f"{'q':>5} {'r1':>5} {'r2':>5} {'r':>5} {'t1':>5} {'t2':>5} {'t':>5}")
    r1, r2 = max(a, b), min(a, b)
    t1, t2 = 0, 1  # Here t represents the inverse of b mod a if GCD=1

    while r2 != 0:
        q = r1 // r2
        r = r1 % r2
        t = t1 - t2 * q
        print(f"{q:5} {r1:5} {r2:5} {r:5} {t1:5} {t2:5} {t:5}")

        r1, r2 = r2, r
        t1, t2 = t2, t

    if r1 == 1:
        mi = t1 % a
        print(f"GCD is {r1}, Multiplicative Inverse of {b} modulo {a} is {mi}\n")
        return r1, mi
    else:
        print(f"GCD is {r1}. Multiplicative Inverse does not exist since numbers are not coprime.\n")
        return r1, None

def main():
    while True:
        print("Menu:")
        print("1. Basic Euclidean Algorithm for GCD")
        print("2. Extended Euclidean Algorithm for GCD and (s,t)")
        print("3. Euclidean Algorithm for GCD and Multiplicative Inverse (MI)")
        print("4. Quit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == '4':
            print("Exiting program!")
            break

        if choice not in {'1', '2', '3'}:
            print("Invalid choice. Please try again.\n")
            continue

        try:
            a = int(input("Enter first number (a): "))
            b = int(input("Enter second number (b): "))
            if a <= 0 or b <= 0:
                print("Please enter positive integers only.\n")
                continue
        except ValueError:
            print("Invalid input. Please enter integers only.\n")
            continue

        if choice == '1':
            basic_euclidean_gcd(a, b)
        elif choice == '2':
            extended_euclidean_gcd_st(a, b)
        elif choice == '3':
            euclidean_gcd_mi(a, b)

if __name__ == "__main__":
    main()
