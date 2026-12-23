# Docker Assignment – Love Calculator

## Project Overview

The Love Calculator is a simple web application built with Python and Flask. It calculates a compatibility percentage between two names and stores calculation records using Redis.

The application is containerised using Docker and deployed using Docker Compose.

## Technologies Used

- Python
- Flask
- Redis
- Docker
- Docker Compose

## Docker Hub Repository

[ibunife/love-calculator](https://hub.docker.com/r/ibunife/love-calculator)

## GitHub Repository

[Docker Assignment](https://github.com/YOUR_GITHUB_USERNAME/docker-assignment)

## Project Structure

```text
docker-assignment/
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── README.md
├── .gitignore
└── screenshots/
    ├── docker-images.png
    ├── dockerhub-repository.png
    ├── docker-volumes.png
    ├── docker-network.png
    └── docker-compose.png
```

## How to Build and Run the Application

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/docker-assignment.git
cd docker-assignment
```

### 2. Build and start the containers

```bash
docker compose up --build -d
```

### 3. Access the application

Open your browser and visit:

http://localhost:5000

### 4. Check running containers

```bash
docker compose ps
```

### 5. Stop the application

```bash
docker compose down
```

## Docker Volume and Persistent Storage

I configured a named Docker volume called `redis_data`.

The volume is mounted at `/data` inside the Redis container.

Redis uses append-only persistence to store calculation records.

This allows calculation data to survive container removal and recreation, provided the volume is not deleted.

## Docker Networking

Docker Compose automatically creates a bridge network called `docker-assignment_default`.

The Flask application communicates with Redis through the service name `redis`.

The Flask container uses the environment variable `REDIS_HOST=redis` to connect to the Redis service on port 6379.

## Docker Compose Services

Two services were defined:

1. **web:** Runs the Flask Love Calculator application on port 5000.
2. **redis:** Stores calculation history and total calculation counts.

Docker Compose manages both services, their networking and persistent storage.

## What I Learned

Through this assignment, I learned how to:

- Build Docker images using a Dockerfile.
- Run applications inside Docker containers.
- Use Docker Compose to manage multiple services.
- Configure communication between containers using Docker networking.
- Use named Docker volumes for persistent storage.
- Push Docker images to a public Docker Hub repository.

## Screenshots

Screenshots demonstrating the Docker image, Docker Hub repository, Docker volumes, Docker network and running Docker Compose services are included in the `screenshots/` directory.

## Author

**Full Name:** David Adegboyega

**Docker Hub:** https://hub.docker.com/r/ibunife/love-calculator
