# NETSIGHT

### Intelligent Network Monitoring & Security Platform

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![Three.js](https://img.shields.io/badge/Three.js-WebGL-black)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Tests](https://img.shields.io/badge/Tests-14%20Passed-brightgreen)
![Version](https://img.shields.io/badge/Version-0.1.0-orange)

## Overview

NETSIGHT is a modular network monitoring and security
intelligence prototype designed to discover network devices,
maintain a centralized device inventory, assess inventory-based
risk indicators, and visualize network assets through an
interactive 3D WebGL interface.

The platform integrates a Python/FastAPI backend with a
JavaScript frontend, persistent SQLite storage, automated
network discovery, and WebSocket-based dashboard updates.

Unlike a static dashboard, NETSIGHT collects real network
information through authorized ARP-based discovery.


## Project Screenshots

### Network Intelligence Dashboard
![Dashboard](screenshots/01-dashboard-overview.png)

### Interactive 3D Network Topology
![3D Network Topology](screenshots/02-webgl-network-topology.png)

### Device Inspection
![Device Inspection](screenshots/03-device-inspection.png)

### Security Events
![Security Events](screenshots/04-security-events.png)

### Live Network Monitoring
![Live Monitoring](screenshots/07-live-monitoring.png)

### FastAPI Swagger Documentation
![Swagger API](screenshots/05-swagger-api.png)

### Automated Testing
![Automated Tests](screenshots/06-automated-tests.png)

## Key Features

- Real network discovery using Scapy and ARP
- Centralized device inventory
- IP and MAC address identification
- Interactive 3D network visualization
- Device inspection and risk-based node coloring
- Explainable heuristic risk scoring
- Security event generation
- Time-window-based alert deduplication
- Automated network discovery
- Online/offline status inference
- WebSocket-based dashboard updates
- Configurable network discovery scope
- REST API with Swagger documentation
- Input validation and HTTP security headers
- Automated testing with Pytest

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | JavaScript, HTML5, CSS3, Vite |
| Visualization | Three.js, WebGL |
| Database | SQLite, SQLAlchemy |
| Network Discovery | Scapy, ARP, Npcap |
| Communication | REST API, WebSocket |
| Validation | Pydantic |
| Testing | Pytest, HTTPX |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[Authorized Local Network] --> B[ARP Discovery Engine]
    B --> C[Device Inventory Service]
    C --> D[(SQLite Database)]
    C --> E[Risk Assessment Engine]
    E --> F[Alert Deduplication Service]
    F --> D
    G[Background Monitoring Service] --> B
    D --> H[FastAPI REST API]
    G --> I[WebSocket Manager]
    H --> J[JavaScript Dashboard]
    I --> J
    J --> K[Three.js WebGL Visualization]
    J --> L[Device Inventory]
    J --> M[Security Events]
```

## Risk Assessment

NETSIGHT uses an explainable heuristic scoring model.

| Indicator | Score |
|---|---:|
| Unknown device type | +15 |
| Unknown hostname | +10 |
| Missing MAC address | +15 |

Risk classifications:

| Score | Classification |
|---|---|
| 0-19 | Informational |
| 20-39 | Low |
| 40-59 | Medium |
| 60-79 | High |
| 80-100 | Critical |

The current indicators measure inventory uncertainty rather
than confirmed malicious activity. High and critical scores
are reserved for future security signal integrations.

## Alert Deduplication

Repeated events with identical device identifiers, event
types, descriptions and risk scores are suppressed within
a 30-minute time window during sequential assessments.

This reduces repetitive notifications without treating
unidentified devices as confirmed threats.

## Automated Monitoring

The monitoring service periodically discovers devices,
updates inventory records, reassesses risk indicators,
and broadcasts update notifications through WebSockets.

Default configuration:

- Monitoring interval: 60 seconds
- Offline inference threshold: 180 seconds
- Automatic monitoring: Disabled by default

## Installation

### Prerequisites

- Python 3.13
- Node.js and npm
- Git
- Npcap for Windows
- Permission to perform ARP discovery on the target network

### Backend Setup

```powershell
git clone https://github.com/Safiq03/NETSIGHT.git
cd NETSIGHT

python -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

Copy-Item .env.example .env
```

Configure NETWORK_CIDR and NETWORK_GATEWAY in the .env file
using the details of your authorized local network.

Start the backend:

```powershell
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

### Frontend Setup

Open a separate terminal:

```powershell
cd frontend
npm ci
npm run dev
```

Open the dashboard:

http://127.0.0.1:5173

Enter your authorized subnet in the network discovery input.

### API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

## Automated Testing

Run the test suite from the project root:

```powershell
python -m pytest tests -v
```

The current suite contains 14 tests covering:

- Device input validation
- Risk scoring
- Network scope restrictions
- FastAPI endpoints
- HTTP security headers

## Security Considerations

- Network discovery is restricted to a configured IPv4 scope.
- Individual scans are limited to 256 addresses.
- Concurrent ARP scans are serialized within one process.
- Dynamic frontend data is rendered using safe text insertion.
- Local environment files and databases are excluded from Git.
- Automatic monitoring is disabled by default.

## Current Limitations

NETSIGHT is a localhost-oriented development prototype,
not a production-ready security platform.

- Authentication and RBAC are not implemented.
- Risk scoring is heuristic-based.
- ARP discovery is limited to the local network segment.
- Visualized links represent logical associations.
- Offline status is inferred from discovery responses.
- Database concurrency protection requires improvement.
- WebSocket origin validation requires implementation.
- Production deployment and comprehensive integration
  testing remain future work.

## Roadmap

- Authentication and role-based access control
- Multi-source security event correlation
- Vulnerability intelligence integration
- Device fingerprinting
- Advanced risk scoring
- PostgreSQL integration
- Docker-based deployment
- Comprehensive integration testing
- Historical analytics and reporting

## Responsible Use

This project is intended for educational, research and
authorized network monitoring purposes only.

Do not scan networks without explicit authorization.

## Author

Mohammed Safiq Nishar S.

M.Sc. Cyber Security

GitHub: https://github.com/Safiq03