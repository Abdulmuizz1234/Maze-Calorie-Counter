import json  # NEW - brings in Python's built in JSON tool
import os    # NEW - lets us check if a file exists

food_log = []
calorie_goal = 2000

DATA_FILE = "data.json"  # NEW - the file where data gets saved


def save_data():  # NEW
    data = {
        "food_log": food_log,
        "calorie_goal": calorie_goal
    }
    with open(DATA_FILE, "w") as file:
        json.dump(data, file)
    print("✓ Data saved.")


def load_data():  # NEW
    global food_log, calorie_goal

    if not os.path.exists(DATA_FILE):
        return

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            food_log = data["food_log"]
            calorie_goal = data["calorie_goal"]
        print("✓ Previous data loaded.")
    except:
        print("Could not load saved data. Starting fresh.")


def show_menu():
    print("\n===== Calorie Tracker =====")
    print("1. Add food")
    print("2. View today's log")
    print("3. Set calorie goal")
    print("4. Quit")


def add_food():
    print("\n--- Add Food ---")
    name = input("Enter food name: ")

    calories = input("Enter calories: ")
    calories = int(calories)

    entry = {"name": name, "calories": calories}
    food_log.append(entry)

    print(f"✓ Added {name} ({calories} calories)")


def view_log():
    print("\n--- Today's Food Log ---")

    if len(food_log) == 0:
        print("No food added yet.")
        return

    for index, entry in enumerate(food_log, start=1):
        print(f"{index}. {entry['name']} — {entry['calories']} calories")

    total = sum(entry["calories"] for entry in food_log)
    print(f"\nTotal: {total} calories")


def set_goal():
    global calorie_goal

    print("\n--- Set Calorie Goal ---")
    print(f"Current goal: {calorie_goal} calories")

    new_goal = input("Enter new daily calorie goal: ")
    calorie_goal = int(new_goal)

    print(f"✓ Goal updated to {calorie_goal} calories")


def show_progress():
    total = sum(entry["calories"] for entry in food_log)
    remaining = calorie_goal - total

    print(f"\n--- Progress ---")
    print(f"Goal:      {calorie_goal} calories")
    print(f"Eaten:     {total} calories")
    print(f"Remaining: {remaining} calories")

    if total >= calorie_goal:
        print("⚠️  You have reached or exceeded your goal!")
    elif remaining <= 200:
        print("⚠️  You are getting close to your goal!")
    else:
        print("✓  You are within your goal. Keep going!")


def main():
    load_data()  # NEW - loads saved data when app starts

    while True:
        show_menu()
        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            add_food()
            show_progress()
            save_data()  # NEW - saves after every food added
        elif choice == "2":
            view_log()
        elif choice == "3":
            set_goal()
            save_data()  # NEW - saves after goal is changed
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


main()