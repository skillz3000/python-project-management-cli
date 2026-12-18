
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import Storage


class ProjectManager:
    """Manage users, projects, tasks, and their relationships."""

    def __init__(self, storage=None):
        """Initialize the manager and load saved data."""
        self.storage = storage or Storage()

        self.users = []
        self.projects = []
        self.tasks = []

        self.load_data()

    def add_user(self, name, email):
        """Create and register a new user."""
        if any(user.email.lower() == email.lower()
               for user in self.users):
            raise ValueError("A user with this email already exists.")

        user = User(name, email)
        self.users.append(user)
        self.save_data()
        return user

    def find_user(self, name):
        """Find a user by name."""
        for user in self.users:
            if user.name.lower() == name.lower():
                return user

        raise ValueError(f"User '{name}' was not found.")

    def find_project(self, title):
        """Find a project by title."""
        for project in self.projects:
            if project.title.lower() == title.lower():
                return project

        raise ValueError(f"Project '{title}' was not found.")

    def find_task(self, title):
        """Find a task by title."""
        for task in self.tasks:
            if task.title.lower() == title.lower():
                return task

        raise ValueError(f"Task '{title}' was not found.")

    def add_project(self, user_name, title, description="", due_date=None):
        """Create a project and associate it with a user."""
        user = self.find_user(user_name)

        project = Project(title, description, due_date)

        user.add_project(project)
        self.projects.append(project)

        self.save_data()
        return project

    def add_task(self, project_title, title, assigned_to=None):
        """Create a task and associate it with a project."""
        project = self.find_project(project_title)

        user = self.find_user(assigned_to) if assigned_to else None

        task = Task(title, user)

        project.add_task(task)
        self.tasks.append(task)

        self.save_data()
        return task

    def complete_task(self, task_title):
        """Mark a task as completed."""
        task = self.find_task(task_title)
        task.complete()

        self.save_data()
        return task

    def save_data(self):
        """Serialize all objects and save them as JSON."""
        data = {
            "users": [
                {
                    "id": user.id,
                    "name": user.name,
                    "email": user.email
                }
                for user in self.users
            ],
            "projects": [
                {
                    "id": project.id,
                    "title": project.title,
                    "description": project.description,
                    "due_date": project.due_date,
                    "owner_id": next(
                        (
                            user.id for user in self.users
                            if project in user.projects
                        ),
                        None
                    )
                }
                for project in self.projects
            ],
            "tasks": [
                {
                    "id": task.id,
                    "title": task.title,
                    "status": task.status,
                    "project_id": next(
                        (
                            project.id for project in self.projects
                            if task in project.tasks
                        ),
                        None
                    ),
                    "assigned_to_id": (
                        task.assigned_to.id
                        if task.assigned_to else None
                    ),
                    "contributor_ids": [
                        user.id for user in task.contributors
                    ]
                }
                for task in self.tasks
            ]
        }

        self.storage.save_data(data)

    def load_data(self):
        """Reconstruct objects and relationships from JSON."""
        data = self.storage.load_data()

        users_by_id = {}
        projects_by_id = {}

        for item in data["users"]:
            user = User(item["name"], item["email"])
            user.id = item["id"]

            self.users.append(user)
            users_by_id[user.id] = user

        for item in data["projects"]:
            project = Project(
                item["title"],
                item.get("description", ""),
                item.get("due_date")
            )
            project.id = item["id"]

            self.projects.append(project)
            projects_by_id[project.id] = project

            owner = users_by_id.get(item.get("owner_id"))
            if owner:
                owner.add_project(project)

        for item in data["tasks"]:
            assigned_user = users_by_id.get(
                item.get("assigned_to_id")
            )

            task = Task(item["title"], assigned_user)
            task.id = item["id"]
            task.status = item.get("status", "pending")

            for contributor_id in item.get("contributor_ids", []):
                contributor = users_by_id.get(contributor_id)
                if contributor:
                    task.add_contributor(contributor)

            project = projects_by_id.get(item.get("project_id"))

            if project:
                project.add_task(task)

            self.tasks.append(task)
