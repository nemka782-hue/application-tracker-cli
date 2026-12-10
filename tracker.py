import json
import os

DATA_FILE = "applications.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(applications):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(applications, file, indent=2)


def add_application(applications):
    company = input("Company name: ").strip()
    position = input("Position: ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()

    if company == "" or position == "":
        print("Company and position cannot be empty.")
        return

    entry = {
        "company": company,
        "position": position,
        "date": date,
        "status": "Applied"
    }
    applications.append(entry)
    save_data(applications)
    print("Application added.")


def list_applications(applications):
    if len(applications) == 0:
        print("No applications yet.")
        return

    print("\n--- Applications ---")
    for i, app in enumerate(applications, start=1):
        print(f"{i}. {app['company']} - {app['position']} ({app['date']}) [{app['status']}]")


def main():
    applications = load_data()

    while True:
        print("\n1. Add application")
        print("2. View all applications")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_application(applications)
        elif choice == "2":
            list_applications(applications)
        elif choice == "3":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()