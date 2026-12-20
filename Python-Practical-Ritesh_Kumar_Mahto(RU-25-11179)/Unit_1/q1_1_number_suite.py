# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=None):
    """Keep asking until a valid integer (with explicit type casting) is entered."""
    while True:
        raw = input(prompt)
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_option():
    n = read_int("Enter a number (>= 2): ", 2)
    print(f"  Prime factors of {n}: {prime_factors(n)}")
    print(f"  {n} is {'a prime' if is_prime(n) else 'not a prime'} number.")


def armstrong_palindrome_option():
    n = read_int("Enter a non-negative number: ", 0)
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  {n} is {'an' if total == n else 'not an'} Armstrong number.")
    print(f"  {n} is {'a' if digits == digits[::-1] else 'not a'} Palindrome.")


def gcd_lcm_option():
    a = read_int("Enter first number (>0): ", 1)
    b = read_int("Enter second number (>0): ", 1)
    x, y = a, b
    while y:                      # Euclid's algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def pyramid_option():
    rows = read_int("Enter number of rows (1-15): ", 1)
    for i in range(1, rows + 1):              # nested loops
        line = " " * (rows - i)
        for j in range(1, i + 1):
            line += str(j) + " "
        for j in range(i - 1, 0, -1):
            line += str(j) + " "
        print(line.rstrip())


def future_option():
    pass  # placeholder for a future feature


MENU = """
===== Number Theory & Pattern Suite =====
1. Prime factors & prime check
2. Armstrong & Palindrome check
3. GCD / LCM
4. Numeric pyramid pattern
5. (Coming soon)
6. Exit
"""


def main():
    while True:
        print(MENU)
        choice = input("Choose an option (1-6): ")
        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("  Invalid choice, try again.")
            continue                          # re-prompt
        if choice == "1":
            prime_option()
        elif choice == "2":
            armstrong_palindrome_option()
        elif choice == "3":
            gcd_lcm_option()
        elif choice == "4":
            pyramid_option()
        elif choice == "5":
            future_option()
            print("  This option is not available yet.")
        else:
            print("Goodbye!")
            break                             # exit


if __name__ == "__main__":
    main()
