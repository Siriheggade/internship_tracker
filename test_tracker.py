import pytest
import database
from tracker import ApplicationTracker


# Create a temporary database for each test
@pytest.fixture
def tracker(tmp_path, monkeypatch):
    test_db = tmp_path / "test_application.db"

    monkeypatch.setattr(database, "DB_NAME", str(test_db))

    return ApplicationTracker()


# 1. Test adding an application
def test_add_application(tracker):
    application_id = tracker.add_application(
        "Intel", "Software Intern", "Applied"
    )

    results = tracker.search_application("Intel")

    assert len(results) == 1
    assert results[0].id == application_id
    assert results[0].company == "Intel"
    assert results[0].role == "Software Intern"
    assert results[0].status == "Applied"


# 2. Test case-insensitive search
def test_case_insensitive_search(tracker):
    tracker.add_application("Google", "Data Intern", "Applied")

    results = tracker.search_application("google")

    assert len(results) == 1
    assert results[0].company == "Google"


# 3. Test updating an application
def test_update_application(tracker):
    application_id = tracker.add_application(
        "Microsoft", "Software Intern", "Applied"
    )

    result = tracker.update_application(
        application_id, "Interview"
    )

    assert result is True

    applications = tracker.search_application("Microsoft")

    assert applications[0].status == "Interview"


# 4. Test deleting an application
def test_delete_application(tracker):
    application_id = tracker.add_application(
        "Amazon", "Backend Intern", "Applied"
    )

    result = tracker.delete_application(application_id)

    assert result is True
    assert tracker.search_application("Amazon") == []


# 5. Test updating an invalid ID
def test_invalid_update(tracker):
    result = tracker.update_application(999, "Interview")

    assert result is False


# 6. Test deleting an invalid ID
def test_invalid_delete(tracker):
    result = tracker.delete_application(999)

    assert result is False


# 7. Test searching for a nonexistent company
def test_search_not_found(tracker):
    tracker.add_application("Intel", "Software Intern", "Applied")

    results = tracker.search_application("XYZ")

    assert results == []


# 8. Test multiple applications at the same company
def test_multiple_applications(tracker):
    id1 = tracker.add_application(
        "Intel", "Software Intern", "Applied"
    )

    id2 = tracker.add_application(
        "Intel", "Hardware Intern", "Interview"
    )

    results = tracker.search_application("Intel")

    assert len(results) == 2
    assert id1 != id2


# 9. Test application statistics
def test_statistics(tracker):
    tracker.add_application("Intel", "Software Intern", "Applied")
    tracker.add_application("Google", "Data Intern", "Applied")
    tracker.add_application("Amazon", "Backend Intern", "Interview")

    statistics = tracker.get_statistics()

    assert statistics == {
        "Applied": 2,
        "Interview": 1
    }


# 10. Test statistics of an empty database
def test_empty_statistics(tracker):
    assert tracker.get_statistics() == {}


# 11. Test empty company validation
def test_empty_company(tracker):
    with pytest.raises(ValueError):
        tracker.add_application("", "Software Intern", "Applied")


# 12. Test empty role validation
def test_empty_role(tracker):
    with pytest.raises(ValueError):
        tracker.add_application("Intel", "", "Applied")


# 13. Test empty status validation
def test_empty_status(tracker):
    with pytest.raises(ValueError):
        tracker.add_application("Intel", "Software Intern", "")


# 14. Test unique IDs after deletion
def test_unique_ids(tracker):
    id1 = tracker.add_application(
        "Intel", "Software Intern", "Applied"
    )

    id2 = tracker.add_application(
        "Google", "Data Intern", "Applied"
    )

    tracker.delete_application(id2)

    id3 = tracker.add_application(
        "Amazon", "Backend Intern", "Applied"
    )

    assert id1 < id2 < id3
    assert id3 != id2


# 15. Test database persistence
def test_persistence(tracker):
    application_id = tracker.add_application(
        "Nvidia", "Embedded Intern", "Applied"
    )

    # Create a new tracker instance
    new_tracker = ApplicationTracker()

    results = new_tracker.search_application("Nvidia")

    assert len(results) == 1
    assert results[0].id == application_id
    assert results[0].company == "Nvidia"
    assert results[0].role == "Embedded Intern"
    assert results[0].status == "Applied"