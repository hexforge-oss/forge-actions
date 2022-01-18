# forge-actions

ci/cd building blocks: node action, python action, reusable workflows

## architecture

- **`action-node/`** — node-based github action
- **`action-py/`** — python-based github action
- **`infra/`** — reusable workflows + terraform

Each service is independently buildable; `docker-compose.yml` wires them
together for local dev.

## running locally

```
docker compose up --build
```

## layout

```
forge-actions/
  action-node/
  action-py/
  infra/
  docker-compose.yml
  Makefile
```

