FROM python:3.12-slim

# Copy the official uv binary into the image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy lockfiles first so Docker caches the dependency layer
# --locked: Forces installation of the exact versions pinned in uv.lock
# --no-dev: Excludes dev-only tools (pytest, httpx) so the production container stays lean.
# --no-install-project: Installs only third-party dependencies into /app/.venv without trying to build the repo itself as a Python package.
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

COPY app.py .
COPY models/iris_model.skops ./models/iris_model.skops

# Activate the virtual environment by adding it to PATH
# so CMD ["uvicorn", ...] automatically runs inside that locked environment.
ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000
# --host 0.0.0.0 binds uvicorn to all network inferfaces inside the container so 
# k8s/docker port mapping can reach it, where 127.0.0.1 only can reach traffic from 
# inside the container
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]