# CLAUDE.md - AI Assistant Instructions

## Project Overview

This is a **Python Flask Single Page Application** with a complete GitLab CI/CD pipeline using self-managed runners with Shell executor. The project includes Docker containerization and Kubernetes deployment to AWS EKS.

## Tech Stack

- **Backend**: Python 3.x with Flask framework
- **Package Manager**: pip with requirements.txt
- **Testing**: pytest with coverage
- **Security**: Bandit (SAST), Safety (dependency scanning)
- **Code Quality**: SonarQube
- **Containerization**: Docker
- **CI/CD**: GitLab CI/CD with Shell Executor
- **Deployment**: Kubernetes on AWS EKS

## Project Structure

```
Project_PythonFlaskSpaShellExecutor/
├── app/                    # Flask application package
│   ├── __init__.py        # App factory
│   ├── routes.py          # Route definitions
│   ├── static/            # Static assets (CSS, JS, images)
│   └── templates/         # Jinja2 templates
├── tests/                  # Test suite
├── run.py                  # Application entry point
├── requirements.txt        # Python dependencies
├── Dockerfile             # Container definition
├── application.yml        # Kubernetes manifest
├── .gitlab-ci.yml         # CI/CD pipeline
└── sonar-project.properties
```

## Key Commands

### Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python3 run.py

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

### Docker
```bash
# Build image
docker build -t python-flask-spa .

# Run container
docker run -p 5000:5000 python-flask-spa
```

### Kubernetes
```bash
# Deploy to cluster
kubectl apply -f application.yml

# Check deployment status
kubectl get pods -n python-flask-app
kubectl get svc -n python-flask-app
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page (HTML) |
| GET | `/health` | Health check (JSON) |
| GET | `/api/info` | Application info (JSON) |
| GET | `/api/status` | Status details (JSON) |

## CI/CD Pipeline Stages

1. **build**: Install dependencies with pip
2. **test**: Run SAST and unit tests
3. **sonarqube**: Code quality analysis (optional)
4. **package**: Docker build and push
5. **deploy**: Kubernetes deployment to EKS

## Shell Executor Specifics

This project uses **Shell Executor**, which means:
- Commands run directly on the runner host
- Docker commands work natively (no DIND needed)
- Software must be pre-installed on runner
- Tags used: `ec2`, `shell`

## Required Runner Software

The shell runner must have:
- Git
- Python 3.x
- pip
- Docker
- kubectl
- AWS CLI

## Environment Variables

### GitLab CI/CD Variables
- `AWS_ACCESS_KEY_ID`: AWS credentials
- `AWS_SECRET_ACCESS_KEY`: AWS credentials
- `AWS_DEFAULT_REGION`: AWS region
- `SONAR_HOST_URL`: SonarQube server URL
- `SONAR_TOKEN`: SonarQube authentication

## Important Notes

1. **Port 5000**: Flask runs on port 5000 by default
2. **Branch Protection**: Unprotect main branch before pushing with force
3. **Docker Login**: Uses GitLab's built-in registry credentials
4. **EKS Config**: Must run `aws eks update-kubeconfig` on runner

## Common Issues

1. **pip not found**: Install with `sudo yum install pip -y`
2. **Docker permission denied**: Run `sudo chmod 777 /var/run/docker.sock`
3. **kubectl not configured**: Run `aws eks update-kubeconfig --name <cluster>`

## Testing Guidelines

- All tests are in `tests/` directory
- Use `pytest` as the test runner
- Aim for 80%+ code coverage
- Run security scans with Bandit

## When Modifying This Project

1. Always update `requirements.txt` when adding dependencies
2. Add tests for new routes/features
3. Update Kubernetes manifest if changing ports
4. Keep Dockerfile optimized with multi-stage builds
