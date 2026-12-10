import json
from application import Application
def save_applications(tracker):
    data = {
        "next_id": tracker.next_id,
        "applications": []
    }

    for a in tracker.applications:
        data["applications"].append(a.to_dict())

    with open("applications.json", "w") as file:
        json.dump(data, file, indent=4)

def load_applications(tracker):
    try:
        with open("applications.json", "r") as file:
            data = json.load(file)
        restored = []
        for item in data["applications"]:
            a = Application(
                item["id"],
                item["company"],
                item["role"],
                item["status"]
            )
            restored.append(a)
        tracker.applications = restored
        tracker.next_id = data["next_id"]
    except FileNotFoundError:
        pass
