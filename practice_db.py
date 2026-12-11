from database import add_application

application_id = add_application(
    "Samsung",
    "Software Intern",
    "Applied"
)

print("Application added with ID:", application_id)