# KuzaDev Day 5 – Flask and MySQL with Docker

## Project Overview
This project demonstrates how to run a Python Flask web application and a MySQL database in separate Docker containers using Docker Compose.

The application retrieves student records from MySQL and displays them on a webpage.

## Technologies Used
- Python (Flask)
- MySQL 8.0
- Docker
- Docker Compose

## Project Structure
```text
Day5/
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/E-Ronoh/KuzaDev-Day-5-Docker-Project.git
   ```

2. Navigate into the project:
   ```bash
   cd KuzaDev-Day-5-Docker-Project
   ```

3. Create a `.env` file:
   ```env
   MYSQL_ROOT_PASSWORD=YourPassword
   ```

4. Build and start the containers:
   ```bash
   docker compose up -d --build
   ```

5. Open the application:
   http://localhost:5000

## Key Learning Outcomes
- Building Docker images using a Dockerfile.
- Running multiple services using Docker Compose.
- Connecting Flask to MySQL.
- Using environment variables.
- Managing persistent database storage with Docker volumes.

## Author
**Edith Ronoh**

[GitHub Profile](https://github.com/E-Ronoh)
