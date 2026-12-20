# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []          # in-memory log of valid calculations
status = {"attempts": 0, "success": 0, "errors": 0}


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b          # may raise ZeroDivisionError
def power(a, b): return math.pow(a, b)   # may raise OverflowError / ValueError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError(f"cannot take square root of negative number {a}")
    return math.sqrt(a)


def log(a, base=10):
    return math.log(a, base)         # ValueError for a <= 0


def sin_deg(a): return round(math.sin(math.radians(a)), 10)
def cos_deg(a): return round(math.cos(math.radians(a)), 10)
def tan_deg(a): return round(math.tan(math.radians(a)), 10)


BINARY = {"1": ("Add", add, "+"), "2": ("Subtract", sub, "-"), "3": ("Multiply", mul, "*"),
          "4": ("Divide", div, "/"), "5": ("Power", power, "^")}
UNARY = {"6": ("Square root", sqrt, "sqrt"), "7": ("Log base 10", log, "log10"),
         "8": ("sin (deg)", sin_deg, "sin"), "9": ("cos (deg)", cos_deg, "cos"),
         "10": ("tan (deg)", tan_deg, "tan")}

MENU = "\n".join(f"{k:>2}. {v[0]}" for k, v in {**BINARY, **UNARY}.items()) + \
       "\n11. Show history\n 0. Exit"


def main():
    while True:
        print("\n--- Scientific Calculator ---")
        print(MENU)
        choice = input("Select: ").strip()
        if choice == "0":
            break
        if choice == "11":
            print("History:" if history else "History is empty.")
            for i, h in enumerate(history, 1):
                print(f"  {i}. {h}")
            continue
        if choice not in BINARY and choice not in UNARY:
            print("  Invalid option.")
            continue
        status["attempts"] += 1
        try:
            if choice in BINARY:
                label, fn, sym = BINARY[choice]
                a = float(input("First number: "))
                b = float(input("Second number: "))
                result = fn(a, b)
                record = f"{a} {sym} {b} = {result}"
            else:
                label, fn, sym = UNARY[choice]
                a = float(input("Number: "))
                result = fn(a)
                record = f"{sym}({a}) = {result}"
        except ValueError as e:
            status["errors"] += 1
            print(f"  ValueError: invalid input or math domain error ({e})")
        except ZeroDivisionError:
            status["errors"] += 1
            print("  ZeroDivisionError: division by zero is not allowed.")
        except OverflowError:
            status["errors"] += 1
            print("  OverflowError: result is too large.")
        except NegativeSqrtError as e:
            status["errors"] += 1
            print(f"  NegativeSqrtError: {e}")
        else:
            status["success"] += 1
            history.append(record)
            print(f"  Result: {record}")
        finally:
            print(f"  [Audit] attempts={status['attempts']} "
                  f"success={status['success']} errors={status['errors']}")
    print("Calculator closed.")


if __name__ == "__main__":
    main()
