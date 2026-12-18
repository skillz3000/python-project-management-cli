
from utils.manager import ProjectManager
from utils.storage import Storage


def test_create_user_project_and_task(tmp_path):
    """Test creating users, projects, and tasks."""
    storage = Storage(str(tmp_path / "test_data.json"))
    manager = ProjectManager(storage)

    user = manager.add_user("Alex", "alex@example.com")

    project = manager.add_project(
        "Alex",
        "CLI Tool",
        "Build a project management application"
    )

    task = manager.add_task(
        "CLI Tool",
        "Build user management",
        "Alex"
    )

    assert user.name == "Alex"
    assert project.title == "CLI Tool"
    assert task.title == "Build user management"
    assert task.status == "pending"

    assert project in user.projects
    assert task in project.tasks


def test_complete_task(tmp_path):
    """Test marking a task as completed."""
    storage = Storage(str(tmp_path / "test_data.json"))
    manager = ProjectManager(storage)

    manager.add_user("Mary", "mary@example.com")
    manager.add_project("Mary", "Website")

    task = manager.add_task("Website", "Build homepage")
    manager.complete_task("Build homepage")

    assert task.status == "completed"


def test_data_persists_after_reload(tmp_path):
    """Test restoring objects and relationships from JSON."""
    storage = Storage(str(tmp_path / "test_data.json"))

    manager = ProjectManager(storage)

    manager.add_user("John", "john@example.com")
    manager.add_project("John", "Mobile App")
    manager.add_task("Mobile App", "Design interface", "John")

    # Create another manager using the same storage.
    restored = ProjectManager(storage)

    user = restored.find_user("John")
    project = restored.find_project("Mobile App")
    task = restored.find_task("Design interface")

    assert project in user.projects
    assert task in project.tasks
    assert task.assigned_to.name == "John"
