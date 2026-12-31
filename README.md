# AV-Issues-SelfHealing

## AI-Powered AV/UC Incident Diagnosis and Self-Healing Platform

### Project Overview

AV-Issues-SelfHealing is a software engineering project designed to explore how AI, automation, and intelligent diagnostics can improve enterprise Audio Visual (AV) and Unified Communications (UC) incident management.

The platform aims to receive AV device alerts, investigate available evidence, identify probable root causes, recommend approved remediation actions, and verify whether the issue has actually been resolved.

### Problem Statement

Enterprise AV environments contain multiple interconnected devices, collaboration platforms, and monitoring systems.

When a device becomes unavailable, engineers often need to investigate several possible causes before identifying the underlying problem.

This project explores how AI-assisted diagnostics and controlled automation can reduce manual troubleshooting effort while maintaining operational safety.

### Initial Use Case

**Cisco Codec Offline**

Example simulated incident:

- Room: Meeting Room 305
- Device: Cisco Room Kit EQ
- Alert: Device Offline
- Last Seen: 10:35 AM
- Current Status: Unreachable

All example incident data is synthetic.

### Planned Architecture

1. Alert Ingestion – Receive alerts from monitoring platforms.
2. Device and Room Identification – Identify the affected endpoint and room.
3. Evidence Collection – Retrieve available device and connectivity information.
4. Knowledge Retrieval – Search relevant AV troubleshooting procedures and historical incidents.
5. AI Diagnosis – Analyse evidence and identify probable causes.
6. Safety and Policy Engine – Validate proposed actions against approved policies.
7. Remediation – Execute permitted recovery actions.
8. Verification – Confirm actual device recovery.
9. Incident Management – Record resolution or escalate for engineering support.

### Technology Stack

| Area | Technology |
|---|---|
| Programming | Python |
| Backend API | FastAPI |
| Data Validation | Pydantic |
| Database | SQLite |
| AI Reasoning | LLM |
| Knowledge Retrieval | RAG |
| Vector Database | ChromaDB |
| Version Control | Git |
| Source Repository | GitHub |

### Development Roadmap

- [x] Git repository initialization
- [x] Initial project security exclusions
- [ ] Python project foundation
- [ ] Incident ingestion API
- [ ] Incident and device database
- [ ] Diagnostic engine
- [ ] Knowledge retrieval and RAG
- [ ] LLM integration
- [ ] Tool calling
- [ ] Safety and policy engine
- [ ] Controlled remediation
- [ ] Recovery verification
- [ ] ServiceNow integration
- [ ] Cisco platform integration

### Safety Principles

- AI recommendations must be supported by available evidence.
- Historical incidents are references, not proof of current root causes.
- Remediation actions must pass deterministic safety checks.
- Successful command execution does not automatically mean successful recovery.
- Unverified incidents must be escalated rather than incorrectly closed.
- No unrestricted production device commands.
- Development uses simulated incidents and synthetic data.

### Current Development Status

**Phase 1 – Project Foundation**

The Git repository has been initialized, and the initial `.gitignore` configuration has been created.

The first working application milestone will be a simulated Cisco codec offline alert ingestion API.

### Disclaimer

This is an independent learning and engineering project. Initial device alerts and integrations are simulated. No production AV infrastructure or confidential enterprise information is used.

## Development Progress

### Milestone 1: FastAPI Incident Ingestion and SQLite Storage

**Completed:**
- Created a FastAPI application.
- Implemented `GET /` and `GET /health` endpoints.
- Implemented `POST /incidents` for incident ingestion.
- Added Pydantic validation using the `IncidentCreate` model.
- Generated unique incident IDs using Python UUID.
- Created a SQLite database and incidents table.
- Persisted incoming incident records with status `RECEIVED`.
- Verified incident persistence using SQLite queries.

### Current API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Application health check |
| POST | `/incidents` | Validate and store an incident |

### Example Incident Reference

`INC-2F69AD5C`

This is synthetic test data used during development.

### Current Development Status

Incident ingestion and SQLite persistence have been implemented and tested. Incident retrieval, AI-assisted diagnosis, RAG, controlled remediation, and external integrations remain future development milestones.

**Note:** Cisco Control Hub is currently represented by simulated incident input. No production Cisco integration or remediation actions are implemented.

