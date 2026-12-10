class Application:
    def __init__(self,id,company,role,status):
        self.id =id
        self.company = company
        self.role = role
        self.status = status

    def update_status(self,new_status):
        self.status = new_status
    def to_dict(self):
        application = {}
        application["id"] = self.id
        application["company"] = self.company
        application["role"] = self.role
        application["status"] = self.status

        return application

    def __str__(self):
        return f"{self.id} | {self.company} | {self.role} | {self.status}"
    

    
