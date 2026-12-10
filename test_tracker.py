import pytest
from tracker import ApplicationTracker
from storage import save_applications, load_applications

# TEST 1: Adding an application
def test_add_application():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Software Intern", "Applied")

    assert len(tracker.applications) == 1
    assert tracker.applications[0].company == "Intel"
    assert tracker.applications[0].role == "Software Intern"
    assert tracker.applications[0].status == "Applied"
    assert tracker.applications[0].id == 1


# TEST 2: Multiple applications to the same company
def test_multiple_applications():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Software Intern", "Applied")
    tracker.add_application("Intel", "Hardware Intern", "Applied")

    assert len(tracker.applications) == 2
    assert tracker.applications[0].id == 1
    assert tracker.applications[1].id == 2


# TEST 3: Case-insensitive search
def test_search_application():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Software Intern", "Applied")
    tracker.add_application("Google", "Data Intern", "Rejected")

    result = tracker.search_application("intel")

    assert len(result) == 1
    assert result[0].company == "Intel"


# TEST 4: Searching for a nonexistent company
def test_search_not_found():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Intern", "Applied")

    result = tracker.search_application("Amazon")

    assert result == []


# TEST 5: Updating application status
def test_update_application():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Intern", "Applied")

    result = tracker.update_application(1, "Interview")

    assert result == True
    assert tracker.applications[0].status == "Interview"


# TEST 6: Updating a nonexistent application
def test_update_invalid_id():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Intern", "Applied")

    result = tracker.update_application(99, "Interview")

    assert result == False
    assert tracker.applications[0].status == "Applied"


# TEST 7: Deleting an application
def test_delete_application():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Intern", "Applied")

    result = tracker.delete_application(1)

    assert result == True
    assert len(tracker.applications) == 0


# TEST 8: Deleting a nonexistent application
def test_delete_invalid_id():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Intern", "Applied")

    result = tracker.delete_application(99)

    assert result == False
    assert len(tracker.applications) == 1


# TEST 9: Checking statistics
def test_get_statistics():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Intern", "Applied")
    tracker.add_application("Google", "Intern", "Rejected")
    tracker.add_application("Amazon", "Intern", "Applied")

    result = tracker.get_statistics()

    assert result == {"Applied": 2, "Rejected": 1}


# TEST 10: Statistics of an empty tracker
def test_empty_statistics():
    tracker = ApplicationTracker()

    result = tracker.get_statistics()

    assert result == {}


# TEST 11: Invalid company name
def test_empty_company():
    tracker = ApplicationTracker()

    with pytest.raises(ValueError):
        tracker.add_application("", "Intern", "Applied")

    assert len(tracker.applications) == 0


# TEST 12: Checking unique IDs after deletion
def test_unique_ids():
    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Intern", "Applied")
    tracker.add_application("Google", "Intern", "Applied")

    tracker.delete_application(2)

    tracker.add_application("Amazon", "Intern", "Applied")

    assert tracker.applications[1].id == 3
    assert tracker.next_id == 4

def test_save_and_load(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    tracker = ApplicationTracker()
    tracker.add_application("Intel", "Intern", "Applied")
    tracker.add_application("Google", "Intern", "Rejected")

    save_applications(tracker)

    new_tracker = ApplicationTracker()
    load_applications(new_tracker)

    assert len(new_tracker.applications) == 2
    assert new_tracker.applications[0].company == "Intel"
    assert new_tracker.applications[1].company == "Google"
    assert new_tracker.applications[1].status == "Rejected"
    assert new_tracker.next_id == 3

def test_missing_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    tracker = ApplicationTracker()
    load_applications(tracker)

    assert tracker.applications == []
    assert tracker.next_id == 1

def test_id_after_restart(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    tracker = ApplicationTracker()

    tracker.add_application("Intel", "Intern", "Applied")
    tracker.add_application("Google", "Intern", "Applied")

    tracker.delete_application(2)

    save_applications(tracker)

    new_tracker = ApplicationTracker()
    load_applications(new_tracker)

    new_tracker.add_application("Amazon", "Intern", "Applied")

    assert new_tracker.applications[1].id == 3
    assert new_tracker.next_id == 4