
import json
import os


class Storage:
    """Handle saving and loading project management data."""

    def __init__(self, filename="data/projects.json"):
        """Initialize storage with a JSON filename."""
        self.filename = filename

    def save_data(self, data):
        """Save application data to a JSON file."""
        directory = os.path.dirname(self.filename)

        if directory:
            os.makedirs(directory, exist_ok=True)

        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

        except (OSError, TypeError) as error:
            raise RuntimeError(
                f"Could not save data: {error}"
            ) from error

    def load_data(self):
        """Load application data from a JSON file."""
        if not os.path.exists(self.filename):
            return {
                "users": [],
                "projects": [],
                "tasks": []
            }

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Invalid JSON data structure.")

            for key in ("users", "projects", "tasks"):
                if not isinstance(data.get(key), list):
                    raise ValueError(
                        f"Invalid or missing '{key}' collection."
                    )

            return data

        except json.JSONDecodeError as error:
            raise ValueError(
                f"JSON file contains invalid data: {error}"
            ) from error

        except OSError as error:
            raise RuntimeError(
                f"Could not load data: {error}"
            ) from error
