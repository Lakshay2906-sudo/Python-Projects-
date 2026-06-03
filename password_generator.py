import random
import string
import math

AMBIGUOUS = set("0Ol1Il")

def get_character_pool(use_upper, use_lower, use_digits, use_symbols, exclude_ambiguous, readable_only):
    pool = ""
    required = []

    if use_upper:
        chars = string.ascii_uppercase
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in AMBIGUOUS)
        pool += chars
        required.append(random.choice(chars))

    if use_lower:
        chars = string.ascii_lowercase
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in AMBIGUOUS)
        pool += chars
        required.append(random.choice(chars))

    if use_digits:
        chars = string.digits
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in AMBIGUOUS)
        if readable_only:
            chars = "".join(c for c in chars if c.isalnum())
        pool += chars
        required.append(random.choice(chars))

    if use_symbols:
        chars = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        if readable_only:
            chars = ""
        pool += chars
        if chars:
            required.append(random.choice(chars))

    return pool, required


def generate_password(length, pool, required):
    required = required[:length]
    remaining = [random.choice(pool) for _ in range(length - len(required))]
    password_list = required + remaining
    random.shuffle(password_list)
    return "".join(password_list)


def password_strength(password):
    score = 0
    if len(password) >= 8:  score += 1
    if len(password) >= 12: score += 1
    if len(password) >= 20: score += 1
    if any(c.isupper() for c in password): score += 1
    if any(c.islower() for c in password): score += 1
    if any(c.isdigit() for c in password): score += 1
    if any(c in string.punctuation for c in password): score += 1

    labels = {
        (0, 2): ("Weak",        "🔴"),
        (3, 4): ("Fair",        "🟡"),
        (5, 5): ("Strong",      "🟢"),
        (6, 7): ("Very Strong", "🟢"),
    }
    for (lo, hi), (label, icon) in labels.items():
        if lo <= score <= hi:
            return label, icon, score

    return "Very Strong", "🟢", score


def entropy_bits(password, pool_size):
    if pool_size <= 1:
        return 0
    return round(len(password) * math.log2(pool_size))


def get_bool(prompt, default=True):
    hint = "[Y/n]" if default else "[y/N]"
    while True:
        val = input(f"  {prompt} {hint}: ").strip().lower()
        if val == "":
            return default
        if val in ("y", "yes"):
            return True
        if val in ("n", "no"):
            return False
        print("  [!] Please enter y or n.")


def get_int(prompt, min_val, max_val, default):
    while True:
        val = input(f"  {prompt} [{min_val}–{max_val}, default {default}]: ").strip()
        if val == "":
            return default
        try:
            v = int(val)
            if min_val <= v <= max_val:
                return v
            print(f"  [!] Enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  [!] Invalid number.")


def print_banner():
    print("""
  ╔════════════════════════════════════╗
  ║       PASSWORD GENERATOR           ║
  ╚════════════════════════════════════╝""")


def print_password_card(password, strength_label, strength_icon, bits):
    sep = "─" * 42
    print(f"""
  ┌{sep}┐
  │  Generated Password                      │
  │                                          │
  │  {password.ljust(40)}│
  │                                          │
  │  Strength : {strength_icon}  {strength_label.ljust(28)}│
  │  Entropy  : ~{str(bits).ljust(3)} bits                       │
  │  Length   : {str(len(password)).ljust(29)}│
  └{sep}┘""")


def main():
    history = []
    print_banner()
    print("  Generate strong, random passwords with custom settings.\n")

    while True:
        print("  ── Configuration ──────────────────────────")
        length      = get_int("Desired password length", 4, 128, 16)
        use_upper   = get_bool("Include uppercase letters (A–Z)", True)
        use_lower   = get_bool("Include lowercase letters (a–z)", True)
        use_digits  = get_bool("Include digits (0–9)",            True)
        use_symbols = get_bool("Include symbols (!@#...)",        True)
        exc_ambig   = get_bool("Exclude ambiguous characters (0, O, l, 1)", False)
        readable    = get_bool("Extra readable (letters + digits only)",    False)

        pool, required = get_character_pool(
            use_upper, use_lower, use_digits, use_symbols, exc_ambig, readable
        )

        if not pool:
            print("\n  [!] No character types selected. Please enable at least one.\n")
            continue

        pool_size = len(set(pool))

        print("\n  ── Generating ─────────────────────────────")
        count = get_int("How many passwords to generate", 1, 20, 1)

        generated = []
        for _ in range(count):
            pw = generate_password(length, pool, required)
            generated.append(pw)
            history.append(pw)

        for i, pw in enumerate(generated, 1):
            label, icon, _ = password_strength(pw)
            bits = entropy_bits(pw, pool_size)
            if count > 1:
                print(f"\n  Password {i} of {count}:")
            print_password_card(pw, label, icon, bits)

        if history:
            show_hist = get_bool("\n  Show session history", False)
            if show_hist:
                print("\n  ── Session History ────────────────────────")
                for j, p in enumerate(history[-10:], 1):
                    lbl, ico, _ = password_strength(p)
                    print(f"  {j:>2}. {ico} {p}  [{lbl}]")

        again = get_bool("\n  Generate another password", True)
        if not again:
            print("\n  Stay secure! 🔒\n")
            break


if __name__ == "__main__":
    main()
