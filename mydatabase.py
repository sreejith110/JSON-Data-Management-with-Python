import json, os

FILE = "data.json"

while True:
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            data = json.load(f)
    else:
        data = []

    print("\n--- [1] View | [2] Insert | [3] Exit ---")
    choice = input("Select: ").lower().strip()

    if choice in ["1", "view"]:
        print("\n--- CURRENT DATA ---")
        print(json.dumps(data, indent=2))

    elif choice in ["2", "insert"]:
        new_entry = {
            "id": len(data) + 1,
            "name": input("Name: "),
            "age": input("Age: "),
            "city": input("City: "),
            "email": input("Email: ")
        }
        data.append(new_entry)
        with open(FILE, "w") as f:
            json.dump(data, f, indent=2)
        print("✅ Saved successfully!")

    elif choice in ["3", "exit"]:
        print("Goodbye!")
        break
    else:
        print(" Invalid. Please type 1, 2, or 3.")