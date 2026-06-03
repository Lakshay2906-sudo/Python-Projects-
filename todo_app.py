import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(tasks):
    text = input("  Task description: ").strip()
    if not text:
        print("  [!] Task cannot be empty.")
        return
    print("  Priority: 1) High  2) Medium  3) Low")
    p = input("  Choose (1/2/3): ").strip()
    priority = {"1": "High", "2": "Medium", "3": "Low"}.get(p, "Medium")
    task = {
        "id": int(datetime.now().timestamp() * 1000),
        "text": text,
        "priority": priority,
        "done": False,
        "created": datetime.now().strftime("%d %b %Y")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"  [+] Task added: \"{text}\" [{priority}]")

def list_tasks(tasks, filter_by="all"):
    filtered = tasks
    if filter_by == "active":
        filtered = [t for t in tasks if not t["done"]]
    elif filter_by == "done":
        filtered = [t for t in tasks if t["done"]]
    elif filter_by in ("high", "medium", "low"):
        filtered = [t for t in tasks if t["priority"].lower() == filter_by]

    if not filtered:
        print("  No tasks found.")
        return

    print()
    for i, t in enumerate(filtered, 1):
        status = "✓" if t["done"] else "○"
        priority_tag = f"[{t['priority']}]".ljust(10)
        text = t["text"]
        if t["done"]:
            text = f"\033[9m{text}\033[0m"  # strikethrough
        print(f"  {i:>2}. [{status}] {priority_tag} {text}  ({t['created']})")
    print()

def complete_task(tasks):
    list_tasks(tasks, "active")
    active = [t for t in tasks if not t["done"]]
    if not active:
        print("  No active tasks.")
        return
    try:
        idx = int(input("  Enter task number to complete: ")) - 1
        task = active[idx]
        for t in tasks:
            if t["id"] == task["id"]:
                t["done"] = True
                break
        save_tasks(tasks)
        print(f"  [✓] Marked as done: \"{task['text']}\"")
    except (ValueError, IndexError):
        print("  [!] Invalid selection.")

def edit_task(tasks):
    list_tasks(tasks)
    if not tasks:
        return
    try:
        idx = int(input("  Enter task number to edit: ")) - 1
        task = tasks[idx]
        print(f"  Current: \"{task['text']}\"")
        new_text = input("  New description (leave blank to keep): ").strip()
        if new_text:
            task["text"] = new_text
        print("  New priority: 1) High  2) Medium  3) Low  (leave blank to keep)")
        p = input("  Choose (1/2/3): ").strip()
        if p in ("1", "2", "3"):
            task["priority"] = {"1": "High", "2": "Medium", "3": "Low"}[p]
        save_tasks(tasks)
        print("  [✓] Task updated.")
    except (ValueError, IndexError):
        print("  [!] Invalid selection.")

def delete_task(tasks):
    list_tasks(tasks)
    if not tasks:
        return
    try:
        idx = int(input("  Enter task number to delete: ")) - 1
        removed = tasks.pop(idx)
        save_tasks(tasks)
        print(f"  [-] Deleted: \"{removed['text']}\"")
    except (ValueError, IndexError):
        print("  [!] Invalid selection.")

def clear_done(tasks):
    before = len(tasks)
    tasks[:] = [t for t in tasks if not t["done"]]
    save_tasks(tasks)
    removed = before - len(tasks)
    print(f"  [-] Cleared {removed} completed task(s).")

def show_stats(tasks):
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    pending = total - done
    pct = int((done / total) * 100) if total else 0
    bar = ("█" * (pct // 5)).ljust(20)
    print(f"""
  ┌─────────────────────────┐
  │  Total   : {str(total).ljust(14)}│
  │  Done    : {str(done).ljust(14)}│
  │  Pending : {str(pending).ljust(14)}│
  │  [{bar}] {pct}%  │
  └─────────────────────────┘""")

def print_menu():
    print("""
  ╔══════════════════════════════╗
  ║        MY TO-DO LIST         ║
  ╠══════════════════════════════╣
  ║  1. View all tasks           ║
  ║  2. View active tasks        ║
  ║  3. View completed tasks     ║
  ║  4. Add task                 ║
  ║  5. Complete a task          ║
  ║  6. Edit a task              ║
  ║  7. Delete a task            ║
  ║  8. Clear completed tasks    ║
  ║  9. Stats                    ║
  ║  0. Exit                     ║
  ╚══════════════════════════════╝""")

def main():
    tasks = load_tasks()
    print("\n  Welcome to your To-Do List App!")
    while True:
        print_menu()
        choice = input("  Choose an option: ").strip()
        if choice == "1":
            list_tasks(tasks)
        elif choice == "2":
            list_tasks(tasks, "active")
        elif choice == "3":
            list_tasks(tasks, "done")
        elif choice == "4":
            add_task(tasks)
        elif choice == "5":
            complete_task(tasks)
        elif choice == "6":
            edit_task(tasks)
        elif choice == "7":
            delete_task(tasks)
        elif choice == "8":
            clear_done(tasks)
        elif choice == "9":
            show_stats(tasks)
        elif choice == "0":
            print("\n  Goodbye! Stay productive. 👋\n")
            break
        else:
            print("  [!] Invalid option. Try again.")

if __name__ == "__main__":
    main()
