# Usage Guide - Python Flask SPA with GitLab CI/CD

## Table of Contents

1. [Local Development](#local-development)
2. [Running Tests](#running-tests)
3. [Docker Usage](#docker-usage)
4. [GitLab CI/CD Setup](#gitlab-cicd-setup)
5. [Infrastructure Setup](#infrastructure-setup)
6. [Kubernetes Deployment](#kubernetes-deployment)
7. [SonarQube Integration](#sonarqube-integration)
8. [Troubleshooting](#troubleshooting)

---

## Local Development

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Project_PythonFlaskSpaShellExecutor
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   .\venv\Scripts\activate   # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python3 run.py
   ```

5. **Access the application**
   - Open browser: `http://localhost:5000`

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_HOST` | `0.0.0.0` | Host to bind to |
| `FLASK_PORT` | `5000` | Port number |
| `FLASK_DEBUG` | `False` | Enable debug mode |
| `SECRET_KEY` | `dev-secret-key` | Flask secret key |

### API Testing

```bash
# Health check
curl http://localhost:5000/health

# Application info
curl http://localhost:5000/api/info

# Status endpoint
curl http://localhost:5000/api/status
```

---

## Running Tests

### Unit Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html

# Generate XML reports for CI
pytest tests/ -v --junitxml=test-results.xml --cov=app --cov-report=xml:coverage.xml
```

### Security Testing

```bash
# Install security tools
pip install bandit safety

# Run Bandit (Python SAST)
bandit -r app/ -f json -o bandit-report.json

# Check dependencies for vulnerabilities
pip freeze > installed-packages.txt
safety check -r installed-packages.txt
```

---

## Docker Usage

### Building the Image

```bash
# Production build
docker build -t python-flask-spa .

# Development build
docker build --target development -t python-flask-spa:dev .
```

### Running the Container

```bash
# Production mode
docker run -d -p 5000:5000 --name flask-app python-flask-spa

# Development mode with volume mount
docker run -d -p 5000:5000 -v $(pwd):/app --name flask-app-dev python-flask-spa:dev

# With environment variables
docker run -d -p 5000:5000 \
  -e FLASK_DEBUG=true \
  -e SECRET_KEY=my-secret-key \
  python-flask-spa
```

### Docker Compose (Optional)

Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  flask-app:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_DEBUG=false
    restart: unless-stopped
```

Run with:
```bash
docker-compose up -d
```

---

## GitLab CI/CD Setup

### 1. Create GitLab Project

1. Go to GitLab and create a new project
2. Push your code:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <gitlab-repo-url>
   git push -u origin main
   ```

### 2. Configure CI/CD Variables

Go to **Settings → CI/CD → Variables** and add:

| Variable | Value | Protected | Masked |
|----------|-------|-----------|--------|
| `AWS_ACCESS_KEY_ID` | Your AWS access key | No | Yes |
| `AWS_SECRET_ACCESS_KEY` | Your AWS secret key | No | Yes |
| `AWS_DEFAULT_REGION` | `us-east-1` | No | No |
| `SONAR_HOST_URL` | SonarQube URL | No | No |
| `SONAR_TOKEN` | SonarQube token | No | Yes |

### 3. Register Shell Runner

On your EC2 instance:

```bash
# Download GitLab Runner
curl -L --output /usr/local/bin/gitlab-runner https://gitlab-runner-downloads.s3.amazonaws.com/latest/binaries/gitlab-runner-linux-amd64
chmod +x /usr/local/bin/gitlab-runner

# Register runner
gitlab-runner register \
  --url https://gitlab.com/ \
  --registration-token YOUR_REGISTRATION_TOKEN \
  --executor shell \
  --description "Shell Runner" \
  --tag-list "ec2,shell"

# Start runner
gitlab-runner run
```

### 4. Unprotect Branch (if needed)

If you get push errors:
1. Go to **Repository → Settings → Protected Branches**
2. Unprotect the `main` branch or adjust permissions

---

## Infrastructure Setup

### Shell Runner Setup (EC2)

1. **Launch EC2 Instance**
   - AMI: Amazon Linux 2
   - Type: t3.medium
   - Storage: 15 GB

2. **Install Required Software**
   ```bash
   # Update system
   sudo yum update -y

   # Install Git
   sudo yum install git -y

   # Install Docker
   sudo yum install docker -y
   sudo systemctl start docker
   sudo systemctl enable docker
   sudo chmod 777 /var/run/docker.sock

   # Install pip
   sudo yum install python3-pip -y

   # Install kubectl
   curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
   chmod +x kubectl
   sudo mv kubectl /usr/local/bin/

   # Install AWS CLI (usually pre-installed on Amazon Linux)
   aws --version
   ```

### EKS Cluster Setup

1. **Create EKS Cluster**
   ```bash
   # Using eksctl
   eksctl create cluster \
     --name python-project \
     --region us-east-1 \
     --nodegroup-name standard-workers \
     --node-type t3.medium \
     --nodes 2
   ```

2. **Configure kubectl**
   ```bash
   aws eks update-kubeconfig --name python-project --region us-east-1
   ```

3. **Verify connection**
   ```bash
   kubectl get nodes
   ```

---

## Kubernetes Deployment

### Manual Deployment

```bash
# Apply the manifest
kubectl apply -f application.yml

# Check deployment status
kubectl get deployments -n python-flask-app
kubectl get pods -n python-flask-app

# Get service URL
kubectl get svc python-flask-service -n python-flask-app
```

### Rollback

```bash
# View rollout history
kubectl rollout history deployment/python-flask-deployment -n python-flask-app

# Rollback to previous version
kubectl rollout undo deployment/python-flask-deployment -n python-flask-app
```

### Scaling

```bash
# Manual scaling
kubectl scale deployment python-flask-deployment --replicas=5 -n python-flask-app

# Autoscaling is configured via HPA in application.yml
kubectl get hpa -n python-flask-app
```

---

## SonarQube Integration

### Setting Up SonarQube Server

1. **Launch EC2 Instance** (t3.medium minimum)

2. **Install Java**
   ```bash
   sudo yum install java-11-openjdk -y
   ```

3. **Install SonarQube**
   ```bash
   # Create sonarqube user
   sudo useradd sonarqube
   sudo passwd sonarqube

   # Download SonarQube
   wget https://binaries.sonarsource.com/Distribution/sonarqube/sonarqube-9.9.0.65466.zip
   sudo unzip sonarqube-*.zip -d /opt/
   sudo chown -R sonarqube:sonarqube /opt/sonarqube-*

   # Start SonarQube
   sudo -u sonarqube /opt/sonarqube-*/bin/linux-x86-64/sonar.sh start
   ```

4. **Access SonarQube**
   - URL: `http://<ec2-ip>:9000`
   - Default login: admin/admin

5. **Create Project Token**
   - Go to **My Account → Security → Generate Tokens**
   - Save the token as `SONAR_TOKEN` in GitLab

### Running SonarQube Analysis Locally

```bash
# Download sonar-scanner
wget https://binaries.sonarsource.com/Distribution/sonar-scanner-cli/sonar-scanner-cli-5.0.1.3006-linux.zip
unzip sonar-scanner-cli-*.zip
export PATH=$PATH:$(pwd)/sonar-scanner-*/bin

# Run analysis
sonar-scanner \
  -Dsonar.host.url=http://your-sonarqube-server:9000 \
  -Dsonar.token=your-token
```

---

## Troubleshooting

### Common Issues

#### 1. pip not found
```bash
sudo yum install python3-pip -y
# or
sudo apt install python3-pip -y
```

#### 2. Permission denied for Docker
```bash
sudo chmod 777 /var/run/docker.sock
# or add user to docker group
sudo usermod -aG docker $USER
newgrp docker
```

#### 3. kubectl not configured
```bash
aws eks update-kubeconfig --name <cluster-name> --region <region>
```

#### 4. GitLab push rejected (protected branch)
- Go to Repository → Settings → Protected Branches
- Unprotect or adjust permissions

#### 5. Docker build fails with network issues
```bash
# Use host network for build
docker build --network=host -t python-flask-spa .
```

#### 6. Kubernetes pods in CrashLoopBackOff
```bash
# Check pod logs
kubectl logs <pod-name> -n python-flask-app

# Describe pod for events
kubectl describe pod <pod-name> -n python-flask-app
```

#### 7. LoadBalancer pending
```bash
# Check AWS security groups
# Ensure EKS node security group allows inbound traffic

# Check if AWS Load Balancer Controller is installed
kubectl get pods -n kube-system | grep aws-load-balancer
```

### Debug Commands

```bash
# GitLab Runner logs
gitlab-runner --debug run

# Docker logs
docker logs <container-id>

# Kubernetes events
kubectl get events -n python-flask-app --sort-by='.metadata.creationTimestamp'

# AWS EKS cluster info
aws eks describe-cluster --name python-project
```

---

## Quick Reference

### Pipeline Stages Flow

```
build → test → sonarqube → package → deploy
  ↓       ↓         ↓          ↓        ↓
 pip   pytest   analysis   docker   kubectl
install  SAST                build    apply
```

### Key URLs

- Application: `http://localhost:5000`
- Health Check: `http://localhost:5000/health`
- API Info: `http://localhost:5000/api/info`
- SonarQube: `http://<sonar-server>:9000`
- GitLab Registry: `registry.gitlab.com/<group>/<project>`

### Key Files

| File | Purpose |
|------|---------|
| `run.py` | Application entry point |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Container definition |
| `application.yml` | Kubernetes manifest |
| `.gitlab-ci.yml` | CI/CD pipeline |
| `sonar-project.properties` | SonarQube config |
