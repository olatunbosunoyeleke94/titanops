# TitanOps

A lightweight Linux infrastructure and observability platform.

## Objectives

- Containerised application deployment
- Infrastructure health monitoring
- Prometheus-compatible metrics
- Automated testing
- CI/CD integration
- Linux service reliability and security

## Technology

- Linux
- Docker
- Python
- FastAPI
- Prometheus
- GitHub Actions

## Initial API

| Endpoint | Purpose |
|---|---|
| /health | Liveness |
| /ready | Readiness |
| /version | Application version |
| /metrics | Prometheus metrics |

## Deployment

From the project root:

    docker-compose -f deployment/compose.yaml up -d --build

## Local access

    curl http://127.0.0.1:8091/health

## License

MIT
