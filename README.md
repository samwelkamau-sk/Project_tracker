# Multi-User Project Management CLI Engine

An enterprise-grade, Object-Oriented command-line engine for managing software developers, system projects, and task backlogs safely persisted to local structured JSON databases.

## Installation & Environment Setup

Ensure you have Python 3.10+ running locally on your workstation.

```bash
# 1. Clone or navigate to your project directory
cd project_tracker

# 2. Set up an isolated environment (Recommended)
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

# 3. Install necessary dependencies from pip package ecosystem
pip install -r requirements.txt

## Sample usage
##Create
python cli.py add-user --name "Francis Kimani" --role "Lead Architect"
python cli.py add-user --name "Alice Smith" --role "Data Engineer"

##  Read
python cli.py list-users

## Update
python cli.py update-user --user-id 1 --role "Principal Cloud Architect"
python cli.py update-user --user-id 2 --name "Alice Jones"

## Delete
python cli.py delete-user --user-id 1

# 4. Add Project for User 1
python cli.py add-project --title "Alpha Engine" --user-id 1

#Add task
python cli.py add-task --project-id 1 --title "Initialize Repository"

#Deleting a project
python cli.py delete-project --project-id 1




```
# Warning
Duplicates with matching titles under the same name are auto-rejected.


