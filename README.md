# Python Flask SPA with GitLab CI/CD (Shell Executor)

A production-ready Python Flask Single Page Application with complete GitLab CI/CD pipeline using self-managed runners with Shell executor. Includes build, test, Docker containerization, and Kubernetes (EKS) deployment.

## Project Overview

This project demonstrates an end-to-end DevOps pipeline for a Python Flask application using GitLab CI/CD with a self-hosted shell runner. The pipeline covers:

- **Build Stage**: Install dependencies using pip
- **Test Stage**: SAST (Static Application Security Testing) analysis
- **SonarQube Stage**: Code quality analysis
- **Package Stage**: Docker image build and push to GitLab Container Registry
- **Deploy Stage**: Kubernetes deployment to AWS EKS

## Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | Python 3.x, Flask |
| Package Manager | pip |
| Testing | pytest, SAST |
| Code Quality | SonarQube |
| Containerization | Docker |
| Container Registry | GitLab Container Registry |
| CI/CD | GitLab CI/CD |
| Runner Type | Self-Managed (Shell Executor) |
| Cloud Platform | AWS (EKS) |
| Orchestration | Kubernetes |

## Project Structure

```
Project_PythonFlaskSpaShellExecutor/
├── app/
│   ├── __init__.py          # Flask app initialization
│   ├── routes.py            # Application routes
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css    # Application styles
│   │   ├── images/
│   │   │   └── logo.png     # Application logo (placeholder)
│   │   └── js/
│   │       └── main.js      # Frontend JavaScript
│   └── templates/
│       └── index.html       # Main HTML template
├── tests/
│   └── test_app.py          # Unit tests
├── run.py                   # Application entry point
├── requirements.txt         # Python dependencies
├── Dockerfile               # Container definition
├── application.yml          # Kubernetes manifest
├── .gitlab-ci.yml           # GitLab CI/CD pipeline
├── sonar-project.properties # SonarQube configuration
├── .gitignore               # Git ignore rules
├── CLAUDE.md                # AI assistant instructions
├── USAGE.md                 # Detailed usage guide
├── CHANGELOG.md             # Version history
└── README.md                # This file
```

## Prerequisites

### Local Development
- Python 3.8+ installed
- pip package manager
- Docker (optional, for containerization)

### CI/CD Infrastructure
- GitLab account with project repository
- Self-managed GitLab Runner with Shell executor
- AWS account with EKS cluster
- SonarQube server (optional)

### Runner Requirements
The shell runner must have installed:
- Git
- Docker
- kubectl
- AWS CLI
- Python 3.x
- pip

## Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Project_PythonFlaskSpaShellExecutor
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Locally
```bash
python3 run.py
```

The application will be available at `http://localhost:5000`

## GitLab CI/CD Pipeline

### Pipeline Stages

```yaml
stages:
  - build      # Install dependencies
  - test       # SAST security testing
  - sonarqube  # Code quality analysis
  - package    # Docker build and push
  - deploy     # Kubernetes deployment
```

### Stage Details

#### Build Stage
- Installs Python dependencies from `requirements.txt`
- Uses pip package manager
- Runs on shell executor

#### Test Stage
- Runs SAST (Static Application Security Testing)
- Uses GitLab's built-in SAST template
- Identifies security vulnerabilities

#### SonarQube Stage (Optional)
- Analyzes code quality metrics
- Requires SonarQube server
- Configurable via environment variables

#### Package Stage
- Builds Docker image
- Tags with commit SHA and 'latest'
- Pushes to GitLab Container Registry

#### Deploy Stage
- Configures AWS credentials
- Deploys to EKS cluster
- Uses kubectl apply

## Docker Configuration

### Building the Image
```bash
docker build -t python-flask-app .
```

### Running the Container
```bash
docker run -p 5000:5000 python-flask-app
```

## Kubernetes Deployment

The `application.yml` includes:
- **Deployment**: 3 replicas of the Flask application
- **Service**: LoadBalancer type for external access

### Manual Deployment
```bash
kubectl apply -f application.yml
```

## Infrastructure Setup

### Setting Up Shell Runner

1. **Launch EC2 Instance**
   ```bash
   # Amazon Linux 2, t3.medium recommended
   ```

2. **Install Required Software**
   ```bash
   # Install Git and Docker
   sudo yum install git docker -y

   # Start Docker service
   sudo systemctl start docker
   sudo systemctl enable docker
   sudo chmod 777 /var/run/docker.sock

   # Install kubectl
   curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
   chmod +x kubectl
   sudo mv kubectl /usr/local/bin/

   # Install pip
   sudo yum install pip -y
   ```

3. **Register GitLab Runner**
   ```bash
   # Download and install GitLab Runner
   curl -L --output /usr/local/bin/gitlab-runner https://gitlab-runner-downloads.s3.amazonaws.com/latest/binaries/gitlab-runner-linux-amd64
   chmod +x /usr/local/bin/gitlab-runner

   # Register runner with shell executor
   gitlab-runner register
   # Select: shell executor
   # Tags: ec2, shell
   ```

### Setting Up EKS Cluster

1. **Create EKS Cluster**
   ```bash
   # Via AWS Console or eksctl
   eksctl create cluster --name python-project --region us-east-1
   ```

2. **Configure kubectl**
   ```bash
   aws eks update-kubeconfig --name python-project --region us-east-1
   ```

### Setting Up SonarQube (Optional)

1. **Launch EC2 Instance** (t3.medium)
2. **Install Java**
   ```bash
   sudo yum install java-11-openjdk -y
   ```
3. **Install and Configure SonarQube**
   ```bash
   # Download SonarQube
   wget https://binaries.sonarsource.com/Distribution/sonarqube/sonarqube-9.9.0.65466.zip
   unzip sonarqube-*.zip
   sudo mv sonarqube-* /opt/sonarqube

   # Start SonarQube
   /opt/sonarqube/bin/linux-x86-64/sonar.sh start
   ```

## Environment Variables

### GitLab CI/CD Variables
Configure these in GitLab → Settings → CI/CD → Variables:

| Variable | Description | Protected |
|----------|-------------|-----------|
| `AWS_ACCESS_KEY_ID` | AWS access key | No |
| `AWS_SECRET_ACCESS_KEY` | AWS secret key | No |
| `AWS_DEFAULT_REGION` | AWS region (e.g., us-east-1) | No |
| `SONAR_HOST_URL` | SonarQube server URL | No |
| `SONAR_TOKEN` | SonarQube authentication token | Yes |

## Testing

### Running Unit Tests
```bash
pytest tests/
```

### Running with Coverage
```bash
pytest --cov=app tests/
```

## Shell Executor vs Docker Executor

This project uses **Shell Executor** which means:
- Commands run directly on the runner's host OS
- No Docker-in-Docker (DIND) service needed for Docker commands
- Faster execution (no container startup overhead)
- Software must be pre-installed on the runner
- Less isolation between jobs

## Troubleshooting

### Common Issues

1. **pip not found**
   ```bash
   sudo yum install pip -y
   # or
   sudo apt install python3-pip -y
   ```

2. **Permission denied for Docker**
   ```bash
   sudo chmod 777 /var/run/docker.sock
   # or add user to docker group
   sudo usermod -aG docker gitlab-runner
   ```

3. **kubectl not configured**
   ```bash
   aws eks update-kubeconfig --name <cluster-name> --region <region>
   ```

4. **Branch protected error during push**
   - Go to Repository → Settings → Protected Branches
   - Unprotect the main branch or adjust permissions

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Author

Generated from GitLab SPA Project course transcripts.
