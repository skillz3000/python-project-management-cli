
import argparse

from utils.manager import ProjectManager
from utils.helpers import (
    console,
    display_message,
    display_table,
    display_error
)


def create_parser():
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        help="Available commands"
    )

    # Add user
    add_user = subparsers.add_parser(
        "add-user",
        help="Create a new user"
    )
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    # List users
    subparsers.add_parser(
        "list-users",
        help="Display all users"
    )

    # Add project
    add_project = subparsers.add_parser(
        "add-project",
        help="Create a project for a user"
    )
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", default="")
    add_project.add_argument("--due-date")

    # List projects
    list_projects = subparsers.add_parser(
        "list-projects",
        help="Display projects"
    )
    list_projects.add_argument("--user")

    # Search projects
    search_projects = subparsers.add_parser(
        "search-projects",
        help="Search for projects"
    )
    search_projects.add_argument("--query", required=True)

    # Add task
    add_task = subparsers.add_parser(
        "add-task",
        help="Add a task to a project"
    )
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)
    add_task.add_argument("--assigned-to")

    # Complete task
    complete_task = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )
    complete_task.add_argument("--task", required=True)

    # List tasks
    list_tasks = subparsers.add_parser(
        "list-tasks",
        help="Display all tasks"
    )
    list_tasks.add_argument("--project")

    return parser


def handle_command(args, manager):
    """Execute the selected CLI command."""

    if args.command == "add-user":
        user = manager.add_user(args.name, args.email)
        display_message(f"User created successfully: {user.name}")

    elif args.command == "list-users":
        if not manager.users:
            display_message("No users found.", "yellow")
            return

        rows = [
            (user.id[:8], user.name, user.email)
            for user in manager.users
        ]

        display_table(
            "Registered Users",
            ["ID", "Name", "Email"],
            rows
        )

    elif args.command == "add-project":
        project = manager.add_project(
            args.user,
            args.title,
            args.description,
            args.due_date
        )

        display_message(
            f"Project '{project.title}' created successfully!"
        )

    elif args.command == "list-projects":
        projects = manager.projects

        if args.user:
            user = manager.find_user(args.user)
            projects = user.projects

        if not projects:
            display_message("No projects found.", "yellow")
            return

        rows = [
            (
                project.title,
                project.description,
                project.due_date or "Not specified",
                len(project.tasks)
            )
            for project in projects
        ]

        display_table(
            "Projects",
            ["Title", "Description", "Due Date", "Tasks"],
            rows
        )

    elif args.command == "search-projects":
        query = args.query.lower()

        results = [
            project for project in manager.projects
            if query in project.title.lower()
            or query in project.description.lower()
        ]

        if not results:
            display_message("No matching projects found.", "yellow")
            return

        rows = [
            (project.title, project.description)
            for project in results
        ]

        display_table(
            "Project Search Results",
            ["Title", "Description"],
            rows
        )

    elif args.command == "add-task":
        task = manager.add_task(
            args.project,
            args.title,
            args.assigned_to
        )

        display_message(
            f"Task '{task.title}' added successfully!"
        )

    elif args.command == "complete-task":
        task = manager.complete_task(args.task)

        display_message(
            f"Task '{task.title}' marked as completed!"
        )

    elif args.command == "list-tasks":
        tasks = manager.tasks

        if args.project:
            project = manager.find_project(args.project)
            tasks = project.tasks

        if not tasks:
            display_message("No tasks found.", "yellow")
            return

        rows = [
            (
                task.title,
                task.status,
                task.assigned_to.name if task.assigned_to else "Unassigned"
            )
            for task in tasks
        ]

        display_table(
            "Tasks",
            ["Title", "Status", "Assigned To"],
            rows
        )

    else:
        display_error("Please provide a valid command.")


def main():
    """Run the project management CLI."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    manager = ProjectManager()

    try:
        handle_command(args, manager)

    except (ValueError, RuntimeError) as error:
        display_error(str(error))


if __name__ == "__main__":
    main()
