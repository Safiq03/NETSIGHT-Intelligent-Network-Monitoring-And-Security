# Security Policy

## Supported Version

NETSIGHT v0.1.0 is a development prototype.

## Deployment Restrictions

The application should only run on localhost.

Do not expose the backend or frontend directly to the
public internet.

## Authorized Discovery

Network discovery must only be performed against networks
owned by the operator or explicitly authorized for testing.

## Data Protection

Do not publish:

- Local environment configuration
- Device inventory databases
- Real MAC addresses
- Private network inventory screenshots
- Credentials or sensitive configuration

## Implemented Controls

- Network scope validation
- Scan size restrictions
- Input validation
- HTTP security headers
- Sequential ARP discovery
- Alert deduplication
- Dependency auditing

## Known Limitations

- No authentication or authorization
- No WebSocket origin validation
- No production TLS configuration
- Incomplete database concurrency protection
- Heuristic-based risk assessment

## Vulnerability Reporting

Please report security concerns privately to the
repository maintainer.