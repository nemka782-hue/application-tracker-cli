def add_application(add_application):
    company = input("Company name: ").strip()
    position = input("Position: ")strip()
    date = input("Date (YYYY-MM-DD)").strip()

    if company == "" or position == "":
        print("Company and position cannot be empty")
        return

    entry = {
        "company": company,
        "position": position,
        "date" date,
        "status": "Applied"
    }
    appilcations.append(entry)
    print("Application added.")

def list_applications(appilcations):
    of len(appilcations) == 0:
    print("No applications yet.")
    return

    print("/n--- Applications ---")
    for i, app in enumerate(applications, start=1):
        print(f"{i}. {app['company']} - {add['position']} ({app['date']}) [{app['status']}]")
    
def main():
    applications =[]

    while True:
        print("\n. Add application")
        print("2. View all applications ")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_application(applications)
        elif choice == "2":
            list_applications(applications)
        elif choice == "3":
            break
                print("Invalid option")

if __name__ == "__main__":
    main()               