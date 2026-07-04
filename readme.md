# CallMissed Backend Engineer Assignment

A high-performance, asynchronous AI gateway built to serve as a unified backend for the CallMissed API ecosystem. This project delivers real-time streaming chat, image asset generation, and multi-modal vision analysis through a clean RESTful architecture.

**Author:** Subham Kumar Dutta

---

##  What Was Built

This project is a fully functional Python backend service designed to cleanly interface with the CallMissed external AI models. Rather than just exposing raw API endpoints, it treats the API as a product by including a lightweight, dark-themed HTML/JS dashboard served directly from the backend for immediate testing and demonstration.

### Core Capabilities:
1. **Streaming Chat (`POST /api/v1/chat`)**: Utilizes `kimi-k2.7-code` to stream reasoning and text completions in real-time using Server-Sent Events (SSE).
2. **Image Generation (`POST /api/v1/images/generations`)**: Connects to `flux-2-klein-9b` to process text-to-image prompts, returning base64/URL payloads.
3. **Vision Analysis (`POST /api/v1/vision`)**: Accepts multipart form data (image + text) and routes it to `kimi-k2.7-code` for multi-modal context analysis.

---

##  Architecture & Technical Decisions

### 1. Framework: FastAPI
FastAPI was chosen over Django or Flask because of its native, out-of-the-box asynchronous capabilities (`async`/`await`). Since this application acts primarily as a proxy/gateway to the CallMissed API, non-blocking I/O is critical. FastAPI ensures the server doesn't freeze up while waiting for large image generations or long reasoning streams to return.

### 2. Networking: HTTPX 
Instead of the standard `requests` library, `httpx.AsyncClient` was implemented to maintain the asynchronous pipeline. It handles the SSE streaming smoothly via `.aiter_lines()`.

### 3. Service Pattern Design
To maintain clean code, the external HTTP logic is completely decoupled from the endpoint routing. 
* `app/main.py` handles purely HTTP requests, CORS, and data validation.
* `app/services.py` handles the actual business logic, payload formatting, and CallMissed API integration.

### 4. The Frontend Trade-off
The assignment allowed for "any frontend you like." Rather than spinning up a heavy standalone Next.js or React repository, I used FastAPI's `Jinja2Templates` to serve a single-file Vanilla JS and CSS dashboard. This trade-off kept the project scoped entirely to backend engineering while still delivering a highly polished, interactive user experience.

---

##  AI Usage Disclosure

As encouraged by the assignment guidelines, AI tools were utilized to accelerate development:
* **Architecture Planning:** Used AI to brainstorm the most efficient folder structure and evaluate the trade-offs between Django Ninja and FastAPI for SSE streaming.
* **Boilerplate & Parsing:** Leveraged AI to rapidly generate the FastAPI boilerplate, Pydantic models, and the complex Vanilla JS chunk-parsing logic required to cleanly render the SSE stream on the frontend dashboard without breaking on split JSON chunks.

---

##  What I Would Add With More Time

Given an expanded timeline, I would implement the following production-grade features:
1. **Database Integration:** Add PostgreSQL/Redis to maintain session state, allowing the chat endpoint to inherently remember conversation history without the frontend needing to pass the entire array every time.
2. **Rate Limiting:** Implement `slowapi` to prevent abuse of the free-tier API key.
3. **Dockerization:** Create a `Dockerfile` and `docker-compose.yml` to standardize the deployment environment.
4. **Comprehensive Error Handling:** Map specific CallMissed API error codes (like rate limits or context window overloads) to custom, user-friendly frontend alerts.

---

##  How to Run Locally

### 1. Prerequisites
You will need a CallMissed API key. Visit [docs.callmissed.com](https://docs.callmissed.com) to generate a free-tier developer key.

### 2. Environment Setup
Clone the repository and navigate into the project directory:
```bash
git clone <your-repo-url>
cd callmissed-backend

###  Local Execution
```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Windows (Git Bash/CMD):
source venv/Scripts/activate

# Install required project dependencies
pip install -r requirements.txt

# Start the local development server
uvicorn app.main:app --reload --port 8000
