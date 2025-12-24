
# 🧠 Multi-Agent AI Platform with CI/CD on AWS

## 📌 Overview

This project implements a **production-grade multi-agent AI platform** using **LangGraph**, **FastAPI**, and **OpenAI GPT**, with support for:

- Multiple independent agent systems
- MCP-based tool servers
- Agent-to-Agent (A2A) communication
- Deep Research Agent with long-horizon reasoning
- Web-based UI
- Full CI/CD pipeline with AWS deployment

The system is designed using a **microservices architecture**, enabling scalability, fault isolation, and independent deployments.

---

## 🏗️ Architecture

### High-Level Flow

```
User
 ↓
System A (UI + Orchestration + LangGraph)
 ↓  A2A
System B (Execution / Evaluation Agents)
 ↓
MCP Server (External Tools)
```

---

## 🧩 Components

| Component | Description |
|--------|------------|
| **System A** | UI, orchestration, planning, reasoning, deep research |
| **System B** | Execution agents for deterministic tasks |
| **MCP Server** | Tool servers exposed as agent skills |
| **UI** | FastAPI-rendered HTML interface |
| **CI/CD** | GitHub Actions + Docker + AWS ECS |

---

## 🤖 Multi-Agent Design

### System A (Orchestrator)
- Built with **LangGraph**
- Agents:
  - Planner Agent
  - Research Agent
  - Deep Research Agent
  - Reasoning Agent
- Integrates OpenAI GPT for intelligent reasoning
- Handles A2A delegation to System B

### System B (Executor)
- Handles deterministic tasks (e.g., computation)
- Designed for fast, reliable execution
- Invoked via Agent-to-Agent (A2A) protocol

### MCP Servers
- Implemented as independent FastAPI services
- Exposed as tools for agents
- Enable modular skill expansion

---

## 🖥️ User Interface

- Built using **FastAPI + HTML + CSS + JavaScript**
- No Node.js dependency (corporate-laptop friendly)
- Features:
  - Clean UI
  - Loading state
  - Error handling
  - Confidence score display

---

## 🔐 LLM Integration

- OpenAI GPT integrated using `langchain-openai`
- API keys handled securely via environment variables
- Graceful fallback for quota or API errors
- Easy switch between MOCK and REAL LLM modes

---

## 🧪 Testing Strategy

- API-level tests using **pytest**
- Health checks for UI and query endpoints
- Tests located at project root for CI compatibility

```
tests/
 └── test_health.py
```

---

## 🐳 Containerization

Each service is containerized using Docker:

| Service | Dockerfile |
|------|-----------|
| System A | `docker/Dockerfile.system_a` |
| System B | `docker/Dockerfile.system_b` |
| MCP Server | `docker/Dockerfile.mcp` |

---

## 🔄 CI/CD Pipeline

### CI (Continuous Integration)
Implemented using **GitHub Actions**:
- Triggered on push to `main`
- Installs dependencies
- Runs tests
- Builds Docker images

### CD (Continuous Deployment)
- Docker images pushed to **Amazon ECR**
- Deployed on **AWS ECS Fargate**
- Rolling deployments with zero downtime

---

## ☁️ AWS Deployment Architecture

| AWS Service | Purpose |
|-----------|--------|
| ECS Fargate | Run agent services |
| ECR | Store Docker images |
| ALB | Public access for System A |
| IAM | Secure access control |
| Secrets Manager | API key management |

- System A exposed publicly
- System B and MCP servers deployed privately
- Secure inter-service communication

---

## 🔐 Environment Variables

```env
OPENAI_API_KEY=your_openai_key
SYSTEM_B_URL=http://system-b:8002
MCP_WEB_URL=http://mcp:8001
```

---

## ▶️ Running Locally

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn system_a.api.routes:app --port 8003
```

Open:
```
http://localhost:8003
```

---

## 📦 CI/CD Workflow File

```
.github/workflows/ci-dc.yml
```

Handles:
- Automated build
- Automated test
- Automated deployment trigger

---

## 🧠 Key Engineering Highlights

- Modular multi-agent design
- MCP-based tool abstraction
- Agent-to-Agent communication
- Long-horizon reasoning
- Secure secrets management
- Cloud-native CI/CD

---

## 🎯 Interview-Ready Summary

> “I built a multi-agent AI platform using LangGraph, deployed as containerized microservices on AWS ECS with a GitHub Actions CI/CD pipeline. The system supports agent collaboration, MCP tools, and scalable deployment with zero downtime.”

---

## 📌 Future Enhancements

- CopilotKit React UI
- Streaming responses
- Agent memory persistence
- Kubernetes deployment
- Observability (Prometheus + Grafana)

---

## 🧑‍💻 Author

**Chandan Kumar**  
Multi-Agent Systems | AI Engineering | Cloud Deployment

---

## ✅ Status

✔ Project Complete  
✔ CI/CD Implemented  
✔ AWS Deployment Ready  

