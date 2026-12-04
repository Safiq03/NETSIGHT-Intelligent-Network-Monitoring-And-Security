# NETSIGHT System Architecture

## Design Principles

- Separation of concerns
- Modular backend services
- Centralized configuration
- Validated API inputs
- Persistent device inventory
- Explainable security assessments
- Event-driven dashboard notifications

## Architecture Layers

```mermaid
flowchart TD
    subgraph Presentation
        A[JavaScript Dashboard]
        B[Three.js Visualization]
    end

    subgraph Communication
        C[REST API]
        D[WebSocket]
    end

    subgraph Application
        E[Discovery Service]
        F[Device Service]
        G[Risk Service]
        H[Correlation Service]
        I[Monitoring Service]
    end

    subgraph Persistence
        J[SQLAlchemy]
        K[(SQLite)]
    end

    A --> B
    A --> C
    D --> A
    C --> E
    C --> F
    C --> G
    I --> E
    I --> D
    E --> F
    G --> H
    F --> J
    H --> J
    J --> K
```

## Backend Structure

- api: REST and WebSocket endpoints
- core: Configuration and middleware
- database: Database connection and sessions
- models: SQLAlchemy database models
- schemas: Pydantic validation models
- services: Application business logic

## Frontend Structure

- components: Dashboard and visualization components
- services: REST and WebSocket communication
- styles: Dashboard styling
- utils: Shared formatting functions

## Monitoring Workflow

1. Discover devices within the configured network scope.
2. Validate and normalize discovered information.
3. Insert or update device inventory records.
4. Evaluate inventory-based risk indicators.
5. Suppress repeated security events.
6. Commit assessment results.
7. Broadcast an update notification.
8. Refresh dashboard data through REST endpoints.

## Design Trade-offs

SQLite was selected for lightweight local development.

Vanilla JavaScript was selected to reduce frontend
framework complexity.

ARP was selected for local IPv4 device discovery.

WebSocket notifications trigger REST data retrieval
rather than transmitting complete inventory snapshots.

These decisions simplify the prototype but introduce
limitations for distributed and enterprise deployments.