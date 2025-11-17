# OpenAI Agent SDK Integration Tasks (SDK-specific)

## Relevant Files

- `src/h_fastapi/config.py` - Configuration management for OpenAI and application settings (add openai-agents config)
- `src/h_fastapi/models/agent.py` - Agent models and database schemas (sessions, runs, results)
- `src/h_fastapi/services/agent_service.py` - Core agent service implementation (wraps `agents.Agent`, `Runner`, sessions)
- `src/h_fastapi/api/agent.py` - FastAPI routes for agent endpoints (start run, send input, fetch results)
- `src/h_fastapi/database/models.py` - Database models for conversation history, sessions, and preferences
- `src/h_fastapi/services/tools.py` - Python function tools wrappers (exposed to agents as Tools)
- `src/h_fastapi/services/guardrails.py` - Input/output validation utilities (Guardrails)
- `src/h_fastapi/services/tracing.py` - Tracing setup / integration with agents' tracing
- `tests/test_agent_service.py` - Unit tests for agent service
- `tests/test_agent_api.py` - Integration tests for agent endpoints
- `requirements.txt` - add `openai-agents` and related dependencies

### Notes

- Tests should be created alongside implementation
- Use pytest for testing: `pytest [optional/path/to/test/file]`
- Prefer async patterns when calling external APIs, but `agents.Runner` supports sync helpers for quick tests
- Key SDK features to leverage: Sessions (SQLAlchemySession/AdvancedSQLiteSession), Tools (function tools), Guardrails, Tracing, Handoffs (optional)

## Tasks

- [ ] 1.0 Project Setup and Dependencies
  - [x] 1.1 Create `requirements.txt` with necessary dependencies (`openai-agents`, `openai`, `sqlalchemy`, `alembic` or `yoyo-migrations`, `python-dotenv`, `pytest`, `httpx`)
  - [x] 1.2 Set up environment variables configuration (`.env` and `.env.example`) including `OPENAI_API_KEY` and optional SDK config values
  - [x] 1.3 Configure OpenAI API authentication setup and verify `openai-agents` can run (simple hello-world script)
  - [x] 1.4 Initialize FastAPI application structure (routes, services package)
  - [x] 1.5 Set up database connection and SQLAlchemy session factory
  - [x] 1.6 Create basic logging and tracing configuration (hook into SDK tracing)
  - [x] 1.7 Set up pytest with test configuration and CI-friendly settings
  - [x] 1.8 Add a small `examples/` script that runs the SDK hello-world example using `Runner.run_sync` to verify installation

- [ ] 2.0 Database Schema and Models Implementation
  - [ ] 2.1 Create SQLAlchemy base model configuration and migration setup (alembic or chosen tool)
  - [ ] 2.2 Implement conversation history and session models compatible with OpenAI Agents Sessions (store runs, items, results)
  - [ ] 2.3 Implement user preferences models
  - [ ] 2.4 Create database migrations and initial seed data
  - [ ] 2.5 Implement model validation with Pydantic (DTOs for API input/output)
  - [ ] 2.6 Create database utility functions for session lookups and cleanup
  - [ ] 2.7 Write unit tests for models and session persistence
  - [ ] 2.8 (Optional) Implement `AdvancedSQLiteSession` or `EncryptedSession` if desired for local/dev use

- [ ] 3.0 Core Agent Service Implementation (SDK-specific)
  - [ ] 3.1 Create `AgentService` class structure that wraps `agents.Agent` and `Runner` from `openai-agents`
  - [ ] 3.2 Implement SDK initialization: load agent instructions, model settings, and register tools
  - [ ] 3.3 Implement session support using `SQLAlchemySession` (or other session extension) so conversation history is stored automatically by SDK
  - [ ] 3.4 Implement function-tools: convert selected Python functions to `Tool` objects (use SDK's function tool helpers / schema generation)
  - [ ] 3.5 Add Guardrails integration for input validation and output checks per run
  - [ ] 3.6 Implement tracing integration (create traces/spans for runs and expose basic trace visualization for debugging)
  - [ ] 3.7 Implement simple handoff pattern (optional): allow delegating tasks to sub-agents
  - [ ] 3.8 Implement run execution helpers: sync and async runners (`Runner.run_sync`, `Runner.run_async` or `Runner.run` patterns)
  - [ ] 3.9 Implement conversation history retrieval and reconciling SDK session items with our DB models
  - [ ] 3.10 Add caching for frequently accessed user preferences or tool results (e.g., LRU / Redis)
  - [ ] 3.11 Write unit tests for the AgentService (mock Runner/Agent where appropriate)
  - [ ] 3.12 Provide example scripts showing common flows (start run, provide input, fetch result)

- [ ] 4.0 API Endpoints Development
  - [ ] 4.1 Create agent router module and register with FastAPI app
  - [ ] 4.2 Implement conversation endpoints:
    - [ ] 4.2.1 `POST /agent/run` - start a new run (accept instructions/initial input)
    - [ ] 4.2.2 `POST /agent/{run_id}/input` - send input to an existing run (if supporting multi-turn)
    - [ ] 4.2.3 `GET  /agent/{run_id}/results` - fetch run results and messages
    - [ ] 4.2.4 `GET  /agent/{user_id}/history` - list past runs/sessions for a user
  - [ ] 4.3 Implement user preferences endpoints (get, update) and ensure preferences are applied when creating runs
  - [ ] 4.4 Add request/response models with Pydantic (include minimal schemas for runs, items, results)
  - [ ] 4.5 Implement input validation and sanitization (use Guardrails for additional checks)
  - [ ] 4.6 Add API documentation with OpenAPI and examples showing how to call the agent endpoints
  - [ ] 4.7 Write integration tests for endpoints using `httpx.AsyncClient` or `TestClient`
  - [ ] 4.8 Implement simple rate limiting (FastAPI middleware or external gateway) to protect OpenAI usage

- [ ] 5.0 Error Handling and Monitoring
  - [ ] 5.1 Implement global exception handlers and map SDK exceptions to HTTP responses
  - [ ] 5.2 Add OpenAI/SDK-specific error handling (rate limits, validation errors, model errors)
  - [ ] 5.3 Implement retry/backoff mechanisms for temporary API failures (use `tenacity` or custom logic)
  - [ ] 5.4 Add request/response logging and structured logs for runs
  - [ ] 5.5 Implement performance monitoring and basic metrics (request counts, latencies, error rates)
  - [ ] 5.6 Add health check endpoints and readiness checks for dependencies (DB, OpenAI connectivity)
  - [ ] 5.7 Create error reporting utilities and integrate with a monitoring provider (Sentry, Prometheus)
  - [ ] 5.8 Write tests for error scenarios and simulate rate limits

- [ ] 6.0 Documentation and Examples
  - [ ] 6.1 Add developer documentation in `docs/` explaining how to configure and run the agents
  - [ ] 6.2 Add example scripts in `examples/` that demonstrate the hello-world, sessions, and tools usage
  - [ ] 6.3 Add a short README section describing environment variables and basic troubleshooting
  - [ ] 6.4 Record a short demo or GIF (optional) showing a run from start to finish
