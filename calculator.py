def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def modulus(a, b):
    if b == 0:
        raise ValueError("Cannot perform modulus by zero.")
    return a % b

def power(a, b):
    return a ** b

OPERATIONS = {
    "1": ("+",  "Addition",       add),
    "2": ("-",  "Subtraction",    subtract),
    "3": ("*",  "Multiplication", multiply),
    "4": ("/",  "Division",       divide),
    "5": ("%",  "Modulus",        modulus),
    "6": ("**", "Power",          power),
}

def print_menu():
    print("""
  ╔══════════════════════════════════╗
  ║       SIMPLE CALCULATOR          ║
  ╠══════════════════════════════════╣
  ║  1.  Addition        ( + )       ║
  ║  2.  Subtraction     ( - )       ║
  ║  3.  Multiplication  ( * )       ║
  ║  4.  Division        ( / )       ║
  ║  5.  Modulus         ( % )       ║
  ║  6.  Power           ( ** )      ║
  ║  0.  Exit                        ║
  ╚══════════════════════════════════╝""")

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  [!] Invalid number. Please try again.")

def format_result(value):
    if value == int(value):
        return str(int(value))
    return f"{value:.10g}"

def main():
    history = []
    print("\n  Welcome to the Simple Calculator!")

    while True:
        print_menu()
        choice = input("  Choose an operation (0–6): ").strip()

        if choice == "0":
            if history:
                print("\n  ── Calculation History ──")
                for i, entry in enumerate(history, 1):
                    print(f"  {i}. {entry}")
            print("\n  Goodbye! Happy calculating. 👋\n")
            break

        if choice not in OPERATIONS:
            print("  [!] Invalid choice. Please select 1–6 or 0 to exit.")
            continue

        symbol, name, func = OPERATIONS[choice]

        print(f"\n  [{name}]")
        a = get_number("  Enter first number  : ")
        b = get_number("  Enter second number : ")

        try:
            result = func(a, b)
            fa, fb, fr = format_result(a), format_result(b), format_result(result)
            expression = f"{fa} {symbol} {fb} = {fr}"
            history.append(expression)
            print(f"""
  ┌─────────────────────────────────┐
  │  {expression.ljust(33)}│
  └─────────────────────────────────┘""")
        except ValueError as e:
            print(f"\n  [!] Error: {e}")

        again = input("\n  Perform another calculation? (y/n): ").strip().lower()
        if again != "y":
            if history:
                print("\n  ── Calculation History ──")
                for i, entry in enumerate(history, 1):
                    print(f"  {i}. {entry}")
            print("\n  Goodbye! Happy calculating. 👋\n")
            break

if __name__ == "__main__":
    main()
