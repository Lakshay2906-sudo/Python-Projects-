import random

CHOICES = ["rock", "paper", "scissors"]
EMOJI   = {"rock": "🪨", "paper": "📄", "scissors": "✂️ "}
BEATS   = {"rock": "scissors", "scissors": "paper", "paper": "rock"}

def print_banner():
    print("""
  ╔══════════════════════════════════════╗
  ║       ROCK  ·  PAPER  ·  SCISSORS   ║
  ╚══════════════════════════════════════╝
  """)

def print_scoreboard(scores, round_num):
    print(f"""
  ┌──────────────────────────────────────┐
  │  Round : {str(round_num).ljust(4)}  You: {str(scores['you']).ljust(4)}  CPU: {str(scores['cpu']).ljust(4)}  Ties: {str(scores['ties']).ljust(3)}│
  └──────────────────────────────────────┘""")

def get_user_choice():
    print("""
  Your move:
    1. 🪨  Rock
    2. 📄  Paper
    3. ✂️   Scissors
    0. 🚪  Quit
    """)
    shortcuts = {
        "1": "rock",    "r": "rock",    "rock": "rock",
        "2": "paper",   "p": "paper",   "paper": "paper",
        "3": "scissors","s": "scissors","scissors": "scissors",
        "0": "quit",    "q": "quit",    "quit": "quit",
    }
    while True:
        val = input("  Enter choice (1/2/3 or r/p/s): ").strip().lower()
        if val in shortcuts:
            return shortcuts[val]
        print("  [!] Invalid choice. Try 1, 2, 3 — or r, p, s.")

def determine_winner(user, cpu):
    if user == cpu:
        return "tie"
    if BEATS[user] == cpu:
        return "win"
    return "lose"

def print_round_result(user, cpu, outcome, round_num):
    eu, ec = EMOJI[user], EMOJI[cpu]
    user_cap = user.capitalize()
    cpu_cap  = cpu.capitalize()

    if outcome == "win":
        result_line = f"  🎉  You win!  {user_cap} beats {cpu_cap}."
        border = "★"
    elif outcome == "lose":
        result_line = f"  😬  Computer wins!  {cpu_cap} beats {user_cap}."
        border = "✗"
    else:
        result_line = f"  🤝  It's a tie!  Both chose {user_cap}."
        border = "="

    print(f"""
  ── Round {round_num} result {'─' * 22}
  You     : {eu}  {user_cap}
  Computer: {ec}  {cpu_cap}
  {result_line}
  {'─' * 40}""")

def print_final_summary(scores, history):
    total = scores["you"] + scores["cpu"] + scores["ties"]
    win_rate = round((scores["you"] / total) * 100) if total else 0

    print(f"""
  ╔══════════════════════════════════════╗
  ║           FINAL SCOREBOARD          ║
  ╠══════════════════════════════════════╣
  ║  Rounds played : {str(total).ljust(20)}║
  ║  Your wins     : {str(scores['you']).ljust(20)}║
  ║  CPU wins      : {str(scores['cpu']).ljust(20)}║
  ║  Ties          : {str(scores['ties']).ljust(20)}║
  ║  Win rate      : {(str(win_rate) + '%').ljust(20)}║
  ╚══════════════════════════════════════╝""")

    if history:
        print("\n  ── Round History ──────────────────────────")
        for i, h in enumerate(history, 1):
            icon = "🟢" if h["outcome"] == "win" else "🔴" if h["outcome"] == "lose" else "🟡"
            print(f"  {i:>2}. {icon} You: {EMOJI[h['you']]} {h['you'].capitalize():<9}"
                  f"  CPU: {EMOJI[h['cpu']]} {h['cpu'].capitalize()}")

def get_bool(prompt, default=True):
    hint = "[Y/n]" if default else "[y/N]"
    while True:
        val = input(f"\n  {prompt} {hint}: ").strip().lower()
        if val == "":
            return default
        if val in ("y", "yes"):
            return True
        if val in ("n", "no"):
            return False
        print("  [!] Please enter y or n.")

def main():
    print_banner()
    print("  Rules: Rock beats Scissors · Scissors beat Paper · Paper beats Rock")
    print("  Tip  : You can also type r / p / s as shortcuts.\n")

    scores = {"you": 0, "cpu": 0, "ties": 0}
    round_num = 0
    history   = []

    while True:
        print_scoreboard(scores, round_num)
        user = get_user_choice()

        if user == "quit":
            break

        cpu = random.choice(CHOICES)
        round_num += 1
        outcome = determine_winner(user, cpu)

        scores[outcome if outcome != "tie" else "ties"] += 1
        history.append({"you": user, "cpu": cpu, "outcome": outcome})

        print_round_result(user, cpu, outcome, round_num)

        play_again = get_bool("Play another round?", True)
        if not play_again:
            break

    print_final_summary(scores, history)
    print("\n  Thanks for playing! 👋\n")

if __name__ == "__main__":
    main()
