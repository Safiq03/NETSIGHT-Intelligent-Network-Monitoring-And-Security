# NETSIGHT API Reference

Base URL: http://127.0.0.1:8000/api/v1

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application health |
| GET | /devices | List registered devices |
| GET | /devices/{id} | Retrieve device details |
| POST | /devices | Register or update a device |
| POST | /discovery/scan | Discover network devices |
| POST | /security/assess | Assess device risk |
| GET | /security/events | Retrieve security events |
| GET | /security/summary | Retrieve risk statistics |
| GET | /monitoring/status | Monitoring status |
| POST | /monitoring/start | Enable monitoring |
| POST | /monitoring/stop | Disable monitoring |
| WS | /monitoring/ws | Live update notifications |

## Discovery Request

Example documentation-only network:

    {
        "network": "192.0.2.0/24"
    }

Replace the example subnet with an authorized local network.

## Response Codes

- 200: Successful request
- 400: Invalid discovery scope
- 404: Device not found
- 409: Database conflict
- 422: Input validation failure
- 500: Internal server error

## Interactive Documentation

http://127.0.0.1:8000/docs

## Authentication

The current prototype does not implement authentication.
Keep the service bound to localhost.