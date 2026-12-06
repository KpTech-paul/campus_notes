# Campus-notes — Flask, MySQL, Docker and Jenkins

Educational academic-notes manager for the DevOps assignment: build/run with Docker, then automate unit and integration tests in Jenkins.

## Features
- Create, list, edit and delete notes
- Search title, subject and content
- MySQL persistence
- Flask web interface
- Pytest unit and integration tests
- Docker Compose and declarative Jenkins pipeline

## Run with Docker
Requirements: Docker Desktop and Docker Compose v2.

```bash
docker compose up --build -d
docker compose ps
docker compose logs -f web
```
Open http://localhost:5000. Stop with `docker compose down`. To also erase the local database volume, use `docker compose down -v`.

## Run tests locally
```bash
python -m venv .venv
```
Windows PowerShell: `.venv\Scripts\Activate.ps1`
Linux/macOS: `source .venv/bin/activate`

```bash
pip install -r requirements.txt
pytest -m "not integration" -v
pytest -m integration -v
```
For a quick local test run, the test fixture uses in-memory SQLite by default. Jenkins overrides the test database URL so integration tests use MySQL.

## Jenkins setup
1. Push this project to a Git repository.
2. Create a Jenkins Pipeline job configured as Pipeline script from SCM.
3. Select the repository and branch containing `Jenkinsfile`.
4. Ensure the Jenkins agent has Docker CLI, Docker Compose v2 and permission to access the Docker daemon.
5. Run the job. Inspect Unit Tests and Integration Tests stages and their JUnit reports.

The pipeline builds the image, starts the MySQL Compose service, runs unit tests using SQLite, then runs integration tests against MySQL. It removes the Compose containers and volume at the end.

If Jenkins itself runs in a container, configure a Docker-capable agent deliberately. Do not expose an unauthenticated Docker daemon to a network.

## Structure
```text
Campus-notes/
├── app/                 # Flask application, models, routes, templates, CSS
├── tests/
│   ├── unit/
│   └── integration/
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── requirements.txt
└── pytest.ini
```

## Presentation checklist
- Demonstrate the web application and CRUD operations.
- Show the Docker image and Flask/MySQL containers.
- Explain unit versus integration tests.
- Show test code and pytest results.
- Trigger Jenkins and show both test stages and JUnit reports.
- Optionally introduce a deliberate failing test to demonstrate pipeline failure.

## Educational-demo limitations
This is not production-ready. Before production use, add authentication and authorization, CSRF protection, secure secret management, database migrations, backups, HTTPS, and a security review. Replace example passwords and secret keys.
