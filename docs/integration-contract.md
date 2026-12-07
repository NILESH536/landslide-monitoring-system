# Component integration contract

For every component, its owner should provide:

- Source repository/path and responsible team member
- Build and startup commands
- Runtime and dependency versions
- Required environment variables (names and safe example values only)
- Ports and service-to-service communication
- Input/output schemas, file formats, and sample files
- CPU, memory, GPU, and storage requirements
- Health-check or readiness endpoint
- Logs and metrics exposed
- External services, credentials/secrets, and required permissions

Never commit real passwords, API keys, cloud access keys, or private data.
