from application import Application
import database
class ApplicationTracker:
    def __init__(self):
        database.initialize_database()

    def add_application(self,company,role,status):
        if not company.strip():
            raise ValueError("Company name cannot be empty")

        if not role.strip():
            raise ValueError("Role cannot be empty")

        if not status.strip():
            raise ValueError("Status cannot be empty")
        return database.add_application(
            company.strip(),
            role.strip(),
            status.strip()
        )
    
    def view_applications(self):
        rows = database.view_applications()

        if not rows:
            print("No applications found.")
            return

        for row in rows:
            a = Application(*row)
            print(a)

    def search_application(self,company):
        rows = database.search_application(company.strip())
        return [Application(*row) for row in rows]

   
    def update_application(self, application_id, status):
        if not status.strip():
            raise ValueError("Status cannot be empty")

        return database.update_application(
            application_id, status.strip()
        )
    
    def delete_application(self,id):
        return database.delete_application(id)
    
    def get_statistics(self):
        return database.get_statistics()