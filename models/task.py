
from uuid import uuid4


class Task:
    """Represent a task within a project."""

    VALID_STATUSES = ("pending", "in progress", "completed")

    def __init__(self, title, assigned_to=None):
        """Initialize a task."""
        self.id = str(uuid4())
        self._title = title
        self._status = "pending"
        self._assigned_to = assigned_to
        self._contributors = []

        if assigned_to is not None:
            self.add_contributor(assigned_to)

    @property
    def title(self):
        """Return the task title."""
        return self._title

    @title.setter
    def title(self, value):
        """Update the task title."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def status(self):
        """Return the task status."""
        return self._status

    @status.setter
    def status(self, value):
        """Update the task status."""
        if value not in self.VALID_STATUSES:
            raise ValueError("Invalid task status.")
        self._status = value

    @property
    def assigned_to(self):
        """Return the assigned user."""
        return self._assigned_to

    @assigned_to.setter
    def assigned_to(self, user):
        """Assign the task to a user."""
        self._assigned_to = user

        if user is not None:
            self.add_contributor(user)

    @property
    def contributors(self):
        """Return task contributors."""
        return self._contributors.copy()

    def add_contributor(self, user):
        """Add a contributor to the task."""
        if user not in self._contributors:
            self._contributors.append(user)

    def remove_contributor(self, user):
        """Remove a contributor from the task."""
        if user in self._contributors:
            self._contributors.remove(user)

        if self._assigned_to == user:
            self._assigned_to = None

    def complete(self):
        """Mark the task as completed."""
        self.status = "completed"

    def __str__(self):
        """Return a readable task description."""
        assigned = (
            self.assigned_to.name
            if self.assigned_to else "Unassigned"
        )

        return (
            f"Task: {self.title} | "
            f"Status: {self.status} | "
            f"Assigned to: {assigned}"
        )
