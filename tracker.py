import json
import os

DATA_FILE = "applications.json"
STATUSES = ["Applied", "Interview", "Rejected", "Offer"]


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


def update_status(applications):
    list_applications(applications)
    if len(applications) == 0:
        return

    try:
        index = int(input("Enter application number to update: ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        return

    if index < 0 or index >= len(applications):
        print("Number out of range.")
        return

    print("Choose new status:")
    for i, status in enumerate(STATUSES, start=1):
        print(f"{i}. {status}")

    try:
        status_idx = int(input("Status number: ")) - 1
    except ValueError:
        print("Invalid status number.")
        return

    if status_idx < 0 or status_idx >= len(STATUSES):
        print("Status out of range.")
        return

    applications[index]["status"] = STATUSES[status_idx]
    save_data(applications)
    print("Status updated.")


def delete_application(applications):
    list_applications(applications)
    if len(applications) == 0:
        return

    try:
        index = int(input("Enter application number to delete: ")) - 1
    except ValueError:
        print("Please enter a valid number.")
        return

    if index < 0 or index >= len(applications):
        print("Number out of range.")
        return

    removed = applications.pop(index)
    save_data(applications)
    print(f"Deleted application for {removed['company']}.")


def show_stats(applications):
    print("\n--- Statistics ---")
    print("Total applications:", len(applications))

    for status in STATUSES:
        count = 0
        for app in applications:
            if app["status"] == status:
                count += 1
        print(f"{status}: {count}")


def main():
    applications = load_data()

    while True:
        print("\n1. Add application")
        print("2. View all applications")
        print("3. Update status")
        print("4. Delete application")
        print("5. Show statistics")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_application(applications)
        elif choice == "2":
            list_applications(applications)
        elif choice == "3":
            update_status(applications)
        elif choice == "4":
            delete_application(applications)
        elif choice == "5":
            show_stats(applications)
        elif choice == "6":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()