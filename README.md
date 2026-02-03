# Smart Service Request Portal (Microservices)

## Overview
Microservices-based portal for creating service requests, filtering them, and updating status:
Open -> In Progress -> Resolved.

## Services
- auth-service (JWT login/verify)
- request-service (create/list/filter/update status workflow)
- notification-service (stores notifications on status change)

## Run (Docker)
```bash
docker compose up --build
