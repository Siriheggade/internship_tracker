from application import Application

class ApplicationTracker:
    def __init__(self):
        self.applications = []
        self.next_id = 1

    def add_application(self,company,role,status):
        if not company.strip():
            raise ValueError("Company name cannot be empty")

        if not role.strip():
            raise ValueError("Role cannot be empty")

        if not status.strip():
            raise ValueError("Status cannot be empty")
        a = Application(self.next_id,company,role,status)
        self.applications.append(a)
        self.next_id +=1
    def view_applications(self):
        if not self.applications:
            print("No applications found")
            return
        for a in self.applications:
            print(a)
    def search_application(self,company):
        match = []
        for a in self.applications:
            if a.company.strip().lower() == company.strip().lower():
                match.append(a)
        return match
    def update_application(self, application_id, status):
        for a in self.applications:
            if a.id == application_id:
                a.update_status(status)
                return True

        return False
    def delete_application(self,id):
        for a in self.applications:
             if(a.id == id):
                 self.applications.remove(a)
                 return True

        return False
    def get_statistics(self):
        count = {}
        for a in self.applications:
            if a.status in count:
                count[a.status] += 1
            else:
                count[a.status] = 1
        return count