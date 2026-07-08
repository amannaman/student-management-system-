import json
from pathlib import Path

DB = Path("students.json")

def load():
    if DB.exists():
        return json.loads(DB.read_text())
    return []

def save(data):
    DB.write_text(json.dumps(data, indent=2))

def add():
    data = load()
    roll = input("Roll No: ")
    if any(s["roll"] == roll for s in data):
        print("Student already exists!")
        return
    name = input("Name: ")
    branch = input("Branch: ")
    data.append({"roll": roll, "name": name, "branch": branch})
    save(data)
    print("Student added.")

def view():
    data = load()
    if not data:
        print("No records found.")
        return
    print("\n--- Students ---")
    for s in data:
        print(f'Roll: {s["roll"]} | Name: {s["name"]} | Branch: {s["branch"]}')

def search():
    roll = input("Enter Roll No: ")
    for s in load():
        if s["roll"] == roll:
            print(s)
            return
    print("Student not found.")

def delete():
    roll = input("Enter Roll No to delete: ")
    data = load()
    new = [s for s in data if s["roll"] != roll]
    if len(new) == len(data):
        print("Student not found.")
    else:
        save(new)
        print("Deleted.")

while True:
    print("\n1.Add\n2.View\n3.Search\n4.Delete\n5.Exit")
    ch = input("Choice: ")
    if ch == "1":
        add()
    elif ch == "2":
        view()
    elif ch == "3":
        search()
    elif ch == "4":
        delete()
    elif ch == "5":
        break
    else:
        print("Invalid choice.")
