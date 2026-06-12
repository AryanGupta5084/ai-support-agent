# 🤖 AI-Powered Customer Support Copilot

An intelligent, full-stack AI customer support agent designed to automate context gathering and draft highly personalized responses to customer tickets. This system integrates advanced LLM orchestration, Retrieval-Augmented Generation (RAG), persistent memory, and tool-calling to simulate a real-world, enterprise-grade AI support assistant.

---

## 📖 Table of Contents

1. [Project Overview](#-project-overview)
2. [Core Features](#-core-features)
3. [Deep Dive: System Architecture](#-deep-dive-system-architecture)
4. [Project Structure](#-project-structure)
5. [API Documentation](#-api-documentation)
6. [User Interface (UI)](#-user-interface-ui)
7. [Installation & Setup](#️-installation--setup)
8. [Continuous Integration & Deployment (CI/CD)](#-continuous-integration--deployment-cicd)

---

## 🔎 Project Overview

The **AI Support Copilot** reduces the time support agents spend researching customer history and company policies. When a customer submits a ticket, the AI Copilot autonomously queries internal databases (Mock CRM), retrieves past customer interactions (Mem0), and searches internal knowledge bases (RAG) to generate a fully contextualized, accurate draft response for the agent to review.

---

## ✨ Core Features

* **Intelligent Response Generation:** Utilizes Groq's Chat LLMs (e.g., Llama 3) to draft highly accurate and polite ticket replies.
* **Persistent Customer Memory (Mem0):** Remembers past customer interactions, preferences, and issues, enabling personalized support without requiring the customer to repeat themselves.
* **Retrieval-Augmented Generation (RAG):** Embeds and searches support documentation (e.g., refund policies) using ChromaDB to ground AI responses in actual company policy.
* **Autonomous Tool Calling:** Empowers the LangChain orchestrator to execute custom Python tools (`get_customer_info`, `get_billing_status`) against a local CRM database.
* **Modern Stack Integration:** Combines a fast backend (FastAPI) with a responsive, user-friendly frontend (Streamlit).
* **Production Ready:** Fully containerized with Docker and features an automated CI/CD deployment pipeline to AWS EC2 via GitHub Actions[cite: 1].

---

## 🏗️ Deep Dive: System Architecture

The project adheres to a strict, layered architecture to ensure separation of concerns, scalability, and maintainability.

<p align="center">
  <img src="assets\System Architecture.png" alt="System Architecture" width="1200">
</p>

The architecture follows a layered design consisting of Presentation, Application, Infrastructure, Domain, and Data Store layers.

### 1. Presentation Layer

* **`app.py` (Streamlit Dashboard):** The frontend interface for support agents to read customer messages, trigger AI drafts, and view the generated responses[cite: 1].
* **`main.py` (FastAPI Routes):** Exposes RESTful API endpoints for the frontend to communicate with the application layer[cite: 1].

### 2. Application Layer

* **`copilot.py` (Orchestrator):** The "brain" of the application[cite: 1]. It utilizes LangChain to combine the LLM, RAG retriever, Mem0 memory module, and CRM tools to synthesize the final draft.

### 3. Infrastructure Layer

* **`tools.py` (Mock CRM + Billing):** Defines the specific tools the LLM can call to fetch live data[cite: 1].
* **`memory.py` (Mem0 + ChromaDB):** Handles the initialization and querying of the Mem0 persistent memory store[cite: 1].
* **`rag.py` (Docs -> ChromaDB):** Manages the ingestion of documents and the vector similarity search using HuggingFace embeddings[cite: 1].
* **`database.py` (SQLite):** Manages connection pooling and basic CRUD operations for the relational database[cite: 1].
* **`config.py` (Settings):** Centralized environment variable and configuration management using Pydantic Settings[cite: 1].

### 4. Domain Layer

* **`models.py`:** Contains strictly typed Pydantic schemas (e.g., `SupportTicket`, `ResponseDraft`, `Customer`) used across all layers for data validation[cite: 1].

### 5. Data Stores

* **`support.db`:** An SQLite database storing relational data (customers, tickets, drafts).
* **`chroma_mem0`:** A local ChromaDB instance dedicated to storing vector embeddings of customer memories.
* **`chroma_rag`:** A local ChromaDB instance dedicated to storing vector embeddings of the Knowledge Base (policies, FAQs).

### 6. External Integrations

* **ChatGroq (LLM):** The external Large Language Model provider powering the reasoning and generation capabilities.

---

## 📁 Project Structure

The repository is organized following clean architecture principles[cite: 1]:

```text
ai-support-agent/
├── .github/
│   └── workflows/
│       └── deploy.yml              # CI/CD deployment pipeline
│
├── src/
│   ├── application/
│   │   └── copilot.py              # LangChain Orchestrator
│   │
│   ├── domain/
│   │   └── models.py               # Pydantic Schemas
│   │
│   ├── infrastructure/
│   │   ├── config.py               # Environment Configuration
│   │   ├── database.py             # SQLite Database Setup
│   │   ├── memory.py               # Mem0 Vector Memory
│   │   ├── rag.py                  # ChromaDB RAG Implementation
│   │   └── tools.py                # CRM API Tools for LLM
│   │
│   └── presentation/
│       ├── app.py                  # Streamlit UI
│       └── main.py                 # FastAPI Application
│
├── assets/
│   ├── architecture.png            # System Architecture Diagram
│   ├── dashboard.png               # Streamlit Dashboard Screenshot
│   ├── response.png                # AI Generated Response Screenshot
│   └── fastapi-ui.png              # FastAPI Swagger Documentation
│
├── Dockerfile                      # Backend Container Configuration
├── docker-compose.yml              # Multi-Container Orchestration
├── requirements.txt                # Python Dependencies
├── README.md                       # Project Documentation
└── .gitignore
```

---

## 🔌 API Documentation

The backend is powered by FastAPI, offering interactive documentation via Swagger UI (`/docs`).

<p align="center">
  <img src="assets\FastAPI UI.png" alt="FastAPI Swagger UI" width="1200">
</p>

The backend exposes REST APIs for ticket management and AI draft generation. Interactive API testing is available through Swagger UI.

### Core Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| **GET** | `/api/tickets/` | Retrieves a list of all currently open support tickets. |
| **POST** | `/api/tickets/` | Submits a new support ticket and triggers the AI Copilot workflow. |

### Data Schemas

* **`SupportTicket`**: Validates incoming ticket data (Ticket ID, Customer ID, Issue Category, Message, Status).
* **`ResponseDraft`**: Validates the outgoing AI response (Generated Reply, Sources Used).

### Example cURL Request

<p align="center">
  <img src="assets\Response.png" alt="AI Generated Response" width="1200">
</p>

The generated response contains personalized information retrieved from customer memory, CRM records, and company policies.

---

## 💻 User Interface (UI)

The frontend is built with **Streamlit**, providing a clean and intuitive dashboard for support agents.

<p align="center">
  <img src="assets\Streamlit Dashboard.png" alt="Streamlit Dashboard" width="1200">
</p>

The support agent can enter a customer query and generate a contextual AI draft response using RAG, Mem0, and CRM tool calling.

### Key UI Components

* **Customer Message View:** Displays the raw query submitted by the user.
* **Generate AI Draft Button:** Triggers the backend FastAPI route.
* **Draft Display Window:** Shows the fully formatted, contextual AI response.
* **Sources Transparency:** Lists the data sources used to generate the response.

---

## ⚙️ Installation & Setup

### Prerequisites

* Docker and Docker Compose
* Git
* A Groq API Key

### Local Development Setup

#### 1. Clone the repository

```bash
git clone <repository-url>
cd ai-support-agent
```

#### 2. Environment Configuration

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_actual_api_key_here
```

#### 3. Deploy using Docker Compose

```bash
docker-compose up --build -d
```

#### 4. Access the Applications

* **Frontend (Streamlit):** `http://localhost:8501`
* **Backend API Docs (FastAPI):** `http://localhost:8000/docs`

---

## 🚀 Continuous Integration & Deployment (CI/CD)

This project implements an automated deployment pipeline using **GitHub Actions**.

* **Workflow File:** `.github/workflows/deploy.yml`
* **Trigger:** The workflow triggers automatically on code pushes to the `main` branch.

### Process

1. Authenticates into the target AWS EC2 production server via SSH using GitHub Secrets.
2. Pulls the latest code from the repository.
3. Triggers a `docker-compose down` followed by `docker-compose up --build -d` to rebuild and restart containers with minimal downtime.
