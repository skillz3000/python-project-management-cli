
class Person:
    """Base class representing a person in the system."""

    def __init__(self, name, email):
        """Initialize a person."""
        self._name = name
        self._email = email

    @property
    def name(self):
        """Return the person's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Update the person's name."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        """Return the person's email."""
        return self._email

    @email.setter
    def email(self, value):
        """Update the person's email."""
        if not isinstance(value, str) or "@" not in value:
            raise ValueError("Invalid email address.")
        self._email = value.strip()

    def __str__(self):
        """Return a readable person description."""
        return f"{self.name} ({self.email})"
