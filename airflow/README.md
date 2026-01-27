# Airflow 3 sample project

This project sets up Apache Airflow 3 in a local environment and includes a sample DAG.

## Structure
- `docker-compose.yaml`: Docker compose file to run Airflow 3 services
- `dags/`: Directory containing sample DAGs
- `.env`: Environment variables for Airflow services

## Usage
1. Install Docker & Docker Compose
2. Create env file
3. Start services: `docker compose up -d`
4. Open Airflow UI at http://localhost:8080
