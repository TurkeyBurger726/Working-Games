from pathlib import Path

TASKS_FILE = Path("tasks.txt")


def load_tasks() -> list[str]:
    if not TASKS_FILE.exists():
        return []
    return [line.strip() for line in TASKS_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]


def save_tasks(tasks: list[str]) -> None:
    TASKS_FILE.write_text("\n".join(tasks) + ("\n" if tasks else ""), encoding="utf-8")


def show_tasks(tasks: list[str]) -> None:
    if not tasks:
        print("\nNo tasks yet.")
        return
    print("\nYour tasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"  {i}. {task}")


def main() -> None:
    tasks = load_tasks()
    print("Simple To-Do Script (type 'help' for commands)")

    while True:
        raw = input("\n> ").strip()
        if not raw:
            continue

        command, _, arg = raw.partition(" ")
        command = command.lower()
        arg = arg.strip()

        if command == "help":
            print("Commands: add <task> | list | done <number> | quit")
        elif command == "add":
            if not arg:
                print("Please provide a task. Example: add Buy milk")
            else:
                tasks.append(f"[ ] {arg}")
                save_tasks(tasks)
                print(f"Added: {arg}")
        elif command == "list":
            show_tasks(tasks)
        elif command == "done":
            if not arg.isdigit() or not (1 <= int(arg) <= len(tasks)):
                print("Enter a valid task number. Example: done 1")
            else:
                idx = int(arg) - 1
                tasks[idx] = tasks[idx].replace("[ ] ", "[x] ", 1)
                save_tasks(tasks)
                print(f"Marked task {arg} as done.")
        elif command in ("quit", "exit"):
            print("Goodbye!")
            break
        else:
            print("Unknown command. Type 'help' to see options.")


if __name__ == "__main__":
    main()