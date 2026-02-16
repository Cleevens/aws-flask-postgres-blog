AWS Cloud-Native Flask Blog 
Overview
This project is a containerized Python/Flask web application connected to a managed PostgreSQL database on AWS. It marks my first successful "Two-Tier" deployment, moving from a local development environment on a Dell laptop into a production-ready cloud architecture.

🛠 Tech Stack
Backend: Python / Flask

Database: PostgreSQL (AWS RDS)

Containerization: Docker & Docker Compose

Container Registry: AWS Elastic Container Registry (ECR)

Compute: AWS EC2 (Amazon Linux 2023)

Networking: VPC, Security Groups, and Inbound Rules

🏛 Architecture Details
Web Tier: The Flask application is packaged into a Docker image and stored in AWS ECR. It runs on an EC2 instance, serving traffic on Port 80.

Database Tier: A managed PostgreSQL instance (RDS) provides persistent storage.

Security: Implemented a Security Group handshake where the database only accepts traffic from the specific Security Group assigned to the web server.

🧠 Challenges & Learning
Being my first cloud deployment, I encountered several "real-world" hurdles that taught me more than any tutorial:

Environment Variables: Learned how to securely pass the DATABASE_URL into a Docker container.

Shell Scripting Quirks: Debugged hidden carriage return characters (\r) in my Dockerfile that were preventing the build from running.

Cloud Firewalls: Configured AWS Inbound Rules to allow Port 80 (Web) and Port 5432 (Database) communication.

🚀 How to Run (Local)
Clone the repo.

Run docker-compose up --build.

Access at http://localhost.

🌐 Live Demo
The application is currently live at: http://52.207.65.254