import argparse, json, os

FILE = "todos.json"

def load():
    return json.load(open(FILE)) if os.path.exists(FILE) else []

def save(items):
    json.dump(items, open(FILE, "w"), indent=2)

def main():
    p = argparse.ArgumentParser(description="Simple to-do CLI")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    a = sub.add_parser("add"); a.add_argument("text")
    d = sub.add_parser("done"); d.add_argument("n", type=int)
    r = sub.add_parser("delete"); r.add_argument("n", type=int)
    args = p.parse_args()

    items = load()
    if args.cmd == "add":
        items.append({"text": args.text, "done": False})
        save(items); print("Added.")
    elif args.cmd == "done":
        items[args.n - 1]["done"] = True
        save(items); print("Done.")
    elif args.cmd == "delete":
        items.pop(args.n - 1)
        save(items); print("Deleted.")
    else:
        for i, t in enumerate(items, 1):
            print(f"{i}. [{'x' if t['done'] else ' '}] {t['text']}")

if __name__ == "__main__":
    main()
