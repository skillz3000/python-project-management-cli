
from uuid import uuid4
from models.person import Person


class User(Person):
    """Represent a user who can manage multiple projects."""

    def __init__(self, name, email):
        """Initialize a user."""
        super().__init__(name, email)
        self.id = str(uuid4())
        self._projects = []

    @property
    def projects(self):
        """Return the user's projects."""
        return self._projects.copy()

    def add_project(self, project):
        """Add a project to the user's collection."""
        if project not in self._projects:
            self._projects.append(project)

    def remove_project(self, project):
        """Remove a project from the user's collection."""
        if project in self._projects:
            self._projects.remove(project)

    def __str__(self):
        """Return a readable user description."""
        return (
            f"User: {self.name} | "
            f"Email: {self.email} | ID: {self.id}"
        )
