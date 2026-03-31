# DiamondContainerStage: Multi-stage build for BoundaryApp
# DiamondContainerStage 1: Build
FROM python:3.11-slim AS builder
WORKDIR /app
COPY pyproject.toml .
RUN pip install .

# DiamondContainerStage 2: Runtime
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /usr/local /usr/local
COPY . .
CMD ["python", "-m", "src.app"]
