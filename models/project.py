
from uuid import uuid4


class Project:
    """Represent a project containing multiple tasks."""

    def __init__(self, title, description="", due_date=None):
        """Initialize a project."""
        self.id = str(uuid4())
        self._title = title
        self._description = description
        self._due_date = due_date
        self._tasks = []

    @property
    def title(self):
        """Return the project title."""
        return self._title

    @title.setter
    def title(self, value):
        """Update the project title."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    @property
    def description(self):
        """Return the project description."""
        return self._description

    @description.setter
    def description(self, value):
        """Update the project description."""
        if not isinstance(value, str):
            raise ValueError("Description must be text.")
        self._description = value.strip()

    @property
    def due_date(self):
        """Return the project due date."""
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        """Update the project due date."""
        self._due_date = value

    @property
    def tasks(self):
        """Return the project's tasks."""
        return self._tasks.copy()

    def add_task(self, task):
        """Add a task to the project."""
        if task not in self._tasks:
            self._tasks.append(task)

    def remove_task(self, task):
        """Remove a task from the project."""
        if task in self._tasks:
            self._tasks.remove(task)

    def __str__(self):
        """Return a readable project description."""
        return (
            f"Project: {self.title} | "
            f"Due: {self.due_date or 'Not specified'} | "
            f"Tasks: {len(self._tasks)}"
        )
