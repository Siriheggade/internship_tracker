from tracker import ApplicationTracker
from storage import save_applications, load_applications

tracker = ApplicationTracker()
load_applications(tracker)

while True:
    print("\nINTERNSHIP APPLICATION TRACKER")
    print("1. Add application")
    print("2. View all applications")
    print("3. Search application")
    print("4. Update application status")
    print("5. Delete application")
    print("6. View statistics")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        company = input("Enter company name: ")
        role = input("Enter role: ")
        status = input("Enter application status: ")

        try:
            tracker.add_application(company, role, status)
            save_applications(tracker)
            print("Application added successfully!")
        except ValueError as e:
            print(e)

    elif choice == "2":
        tracker.view_applications()

    elif choice == "3":
        comp = input("Enter company name to search: ")
        
        a = tracker.search_application(comp)
        if not a:
            print("No matching applications found.")
        else:
            for i in a:
                print(i)
    
    elif choice == "4":
        try:
            application_id = int(input("Enter application ID: "))
            status = input("Enter updated status: ").strip()

            if not status:
                raise ValueError("Status cannot be empty.")

            if tracker.update_application(application_id, status):
                save_applications(tracker)
                print("Application updated successfully!")
            else:
                print("Application ID not found.")

        except ValueError as e:
            print("Invalid input:", e)
    
    elif choice == "5":
        try:
            application_id = int(input("Enter application ID to delete: "))

            if tracker.delete_application(application_id):
                save_applications(tracker)
                print("Application deleted successfully!")
            else:
                print("Application ID not found.")

        except ValueError:
            print("Invalid ID. Please enter an integer.")

    elif choice == "6":

        a = tracker.get_statistics()
        if not a:
            print("No applications available.")
        else:
            print("\nApplication Statistics:")
            for status, count in a.items():
                print(f"{status}: {count}")

    elif choice == "7":
        print("Exiting application tracker. Goodbye!")
        break
    else:
        print("invalid option! Please enter a number from 1 to 7.")
    
    
    
    
        