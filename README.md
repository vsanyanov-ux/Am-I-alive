# Am-I-alive? 🛡️

A robust FastAPI application template with built-in self-diagnostics, graceful shutdown, and Docker integration. This project demonstrates how to build resilient systems that communicate their health status to infrastructure like Docker or Kubernetes.

## 🚀 Features

- **FastAPI Framework**: High-performance asynchronous API.
- **Self-Health Monitoring**: Custom `/health` endpoint checking:
  - **PostgreSQL**: Verifies connectivity with `SELECT 1`.
  - **Redis**: Checks responsiveness with `PING`.
- **Graceful Shutdown**: Utilizes FastAPI `lifespan` events to correctly close connection pools, preventing data corruption.
- **Docker Ready**:
  - **HEALTHCHECK**: Built-in Docker instruction to poll status every 30s.
  - **Orchestration**: `docker-compose.yml` with health-dependent startup (app waits for DB & Redis).

## 🛠️ Tech Stack

- **Backend**: FastAPI, Uvicorn
- **Database**: PostgreSQL (via `asyncpg`)
- **Cache**: Redis (via `redis-py`)
- **Infrastructure**: Docker, Docker Compose

## 🚦 Getting Started

### Prerequisites

- Docker & Docker Compose
- Python 3.11+ (for local development)

### Quick Start (Docker)

1. Clone the repository:
   ```bash
   git clone https://github.com/vsanyanov-ux/Am-I-alive.git
   cd "Am-I-alive"
   ```

2. Spin up the environment:
   ```bash
   docker compose up --build -d
   ```

3. Check health status:
   - **Docker PS**: `docker ps` (Look for `(healthy)` status)
   - **Manual Check**: `curl http://localhost:8000/health`

### Local Development

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## 📊 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | `/`      | Welcome message |
| GET    | `/health`| System diagnostics (Postgres & Redis) |

## 🏗️ Architecture Analogy

Think of this API as a **Waiter** in a restaurant:
- **Client (Guest)**: Requests health status.
- **API (Waiter)**: Receives the request and checks the "Kitchen".
- **Postgres/Redis (Kitchen)**: Prepared resources.
The Waiter ensures the Guest only gets a "Ready" response if the Kitchen is fully operational.
