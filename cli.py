import argparse
from storage.data_manager import DataManager
from models.user import User
from models.project import Project
from models.task import Task
from rich.console import Console
from rich.table import Table

console = Console()
db = DataManager()

def handle_add_user(args):
    try:
        for existing_user in db.users.values():
            if existing_user.name.lower() == args.name.lower().strip() and \
               existing_user.role.lower() == args.role.lower().strip():
                console.print(f"[bold yellow]Warning:[/bold yellow] User '{args.name}' with role '{args.role}' is already created.")
                return  

        new_id = db.get_next_user_id()
        user = User(user_id=new_id, name=args.name, role=args.role)
        db.users[new_id] = user
        db.save_data()
        console.print(f"[bold green]Success:[/bold green] Added {user}")
    except ValueError as e:
        console.print(f"[bold red]Error:[/bold red] {e}")

def handle_list_users(args):
    if not db.users:
        console.print("[yellow]No users registered in system.[/yellow]")
        return
    table = Table(title="Registered Network Users")
    table.add_column("ID", justify="center", style="cyan")
    table.add_column("Name", style="magenta")
    table.add_column("Role", style="green")
    
    for user in db.users.values():
        table.add_row(str(user.id), user.name, user.role)
    console.print(table)

def handle_add_project(args):
    if args.user_id not in db.users:
        console.print(f"[bold red]Error:[/bold red] Assigned User ID {args.user_id} does not exist.")
        return
        
    for existing_project in db.projects.values():
        if existing_project.user_id == args.user_id and \
           existing_project.title.lower() == args.title.lower().strip():
            console.print(f"[bold yellow]Warning:[/bold yellow] Project '{args.title}' is already created for User {args.user_id}.")
            return  # Exit early

    new_id = db.get_next_project_id()
    project = Project(project_id=new_id, title=args.title, user_id=args.user_id)
    db.projects[new_id] = project
    db.save_data()
    console.print(f"[bold green]Success:[/bold green] Created {project}")

def handle_list_projects(args):
    filtered_projects = db.projects.values()
    if args.user_id is not None:
        filtered_projects = [p for p in filtered_projects if p.user_id == args.user_id]
        
    if not filtered_projects:
        console.print("[yellow]No target system projects located.[/yellow]")
        return

    table = Table(title="System Tracked Projects")
    table.add_column("Project ID", justify="center", style="cyan")
    table.add_column("Project Title", style="bold white")
    table.add_column("Owner ID", justify="center", style="magenta")
    table.add_column("Tasks Backlog Count", justify="center", style="green")

    for p in filtered_projects:
        table.add_row(str(p.id), p.title, str(p.user_id), str(len(p.tasks)))
    console.print(table)

def handle_add_task(args):
    if args.project_id not in db.projects:
        console.print(f"[bold red]Error:[/bold red] Target Project ID {args.project_id} does not exist.")
        return
    new_id = db.get_next_task_id()
    task = Task(task_id=new_id, title=args.title)
    db.projects[args.project_id].add_task(task)
    db.save_data()
    console.print(f"[bold green]Success:[/bold green] Appended Task {new_id} to Project {args.project_id}")
# ==========================================
# UPDATE HANDLERS
# ==========================================

def handle_update_user(args):
    if args.user_id not in db.users:
        console.print(f"[bold red]Error:[/bold red] User ID {args.user_id} does not exist.")
        return
    
    user = db.users[args.user_id]
    if args.name:
        user.name = args.name
    if args.role:
        user.role = args.role
        
    db.save_data()
    console.print(f"[bold green]Success:[/bold green] Updated User {args.user_id} -> {user}")


def handle_update_project(args):
    if args.project_id not in db.projects:
        console.print(f"[bold red]Error:[/bold red] Project ID {args.project_id} does not exist.")
        return
        
    project = db.projects[args.project_id]
    if args.title:
        project.title = args.title
    if args.user_id:
        if args.user_id not in db.users:
            console.print(f"[bold red]Error:[/bold red] New Owner User ID {args.user_id} does not exist.")
            return
        project.user_id = args.user_id
        
    db.save_data()
    console.print(f"[bold green]Success:[/bold green] Updated Project {args.project_id}")


# ==========================================
# DELETE HANDLERS
# ==========================================

def handle_delete_user(args):
    if args.user_id not in db.users:
        console.print(f"[bold red]Error:[/bold red] User ID {args.user_id} does not exist.")
        return
        
    # Cascade delete: clean up projects owned by this user
    projects_to_remove = [p_id for p_id, proj in db.projects.items() if proj.user_id == args.user_id]
    for p_id in projects_to_remove:
        del db.projects[p_id]
        
    del db.users[args.user_id]
    db.save_data()
    console.print(f"[bold green]Success:[/bold green] Deleted User {args.user_id} and their associated projects.")


def handle_delete_project(args):
    if args.project_id not in db.projects:
        console.print(f"[bold red]Error:[/bold red] Project ID {args.project_id} does not exist.")
        return
        
    del db.projects[args.project_id]
    db.save_data()
    console.print(f"[bold green]Success:[/bold green] Deleted Project {args.project_id}")
def handle_complete_task(args):
    found = False
    for p in db.projects.values():
        for t in p.tasks:
            if t.id == args.task_id:
                t.mark_complete()
                found = True
                break
    if found:
        db.save_data()
        console.print(f"[bold green]Success:[/bold green] Task {args.task_id} marked complete.")
    else:
        console.print(f"[bold red]Error:[/bold red] Task ID {args.task_id} not found anywhere in system database.")

def main():
    parser = argparse.ArgumentParser(description="Multi-User Project Engine CLI Ecosystem Proxy")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Subcommand: add-user
    p_add_user = subparsers.add_parser("add-user", help="Register a system workspace engineer")
    p_add_user.add_argument("--name", required=True, help="Full character literal name")
    p_add_user.add_argument("--role", required=True, help="Functional title deployment assignment")
    p_add_user.set_defaults(func=handle_add_user)

    # Subcommand: list-users
    p_list_users = subparsers.add_parser("list-users", help="List registered network users")
    p_list_users.set_defaults(func=handle_list_users)

    # Subcommand: add-project
    p_add_proj = subparsers.add_parser("add-project", help="Create a brand new system project instance")
    p_add_proj.add_argument("--title", required=True, help="Functional title designation")
    p_add_proj.add_argument("--user-id", type=int, required=True, help="System ID of project owner")
    p_add_proj.set_defaults(func=handle_add_project)

    # Subcommand: list-projects
    p_list_proj = subparsers.add_parser("list-projects", help="Query all system tracking projects")
    p_list_proj.add_argument("--user-id", type=int, help="Optional user ID filter toggle constraint")
    p_list_proj.set_defaults(func=handle_list_projects)

    # Subcommand: add-task
    p_add_task = subparsers.add_parser("add-task", help="Append a project execution task object")
    p_add_task.add_argument("--project-id", type=int, required=True, help="Parent target project identity marker")
    p_add_task.add_argument("--title", required=True, help="Literal title payload string describing task actions")
    p_add_task.set_defaults(func=handle_add_task)

    # Subcommand: complete-task
    p_comp_task = subparsers.add_parser("complete-task", help="Execute status shift closing task payload")
    p_comp_task.add_argument("--task-id", type=int, required=True, help="Target identity key value")
    p_comp_task.set_defaults(func=handle_complete_task)
    
    # Subcommand: update-user
    p_up_user = subparsers.add_parser("update-user", help="Modify an existing user asset")
    p_up_user.add_argument("--user-id", type=int, required=True, help="Target User database ID")
    p_up_user.add_argument("--name", help="New name value string")
    p_up_user.add_argument("--role", help="New role title assignment string")
    p_up_user.set_defaults(func=handle_update_user)

    # Subcommand: update-project
    p_up_proj = subparsers.add_parser("update-project", help="Modify an existing tracked project")
    p_up_proj.add_argument("--project-id", type=int, required=True, help="Target Project database ID")
    p_up_proj.add_argument("--title", help="New project title mapping")
    p_up_proj.add_argument("--user-id", type=int, help="Reassign project to a new User ID")
    p_up_proj.set_defaults(func=handle_update_project)

    # Subcommand: delete-user
    p_del_user = subparsers.add_parser("delete-user", help="Purge a user and their cascades from database")
    p_del_user.add_argument("--user-id", type=int, required=True, help="Target identity ID")
    p_del_user.set_defaults(func=handle_delete_user)

    # Subcommand: delete-project
    p_del_proj = subparsers.add_parser("delete-project", help="Remove project from database")
    p_del_proj.add_argument("--project-id", type=int, required=True, help="Target identity ID")
    p_del_proj.set_defaults(func=handle_delete_project)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()