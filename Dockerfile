FROM python:3.12-slim

WORKDIR /app

# Install only runtime serving dependencies
RUN pip install --no-cache-dir fastapi uvicorn numpy scikit-learn skops prometheus-fastapi-instrumentator

COPY app.py .
COPY models/iris_model.skops ./models/iris_model.skops

EXPOSE 8000
# --host 0.0.0.0 binds uvicorn to all network inferfaces inside the container so 
# k8s/docker port mapping can reach it, where 127.0.0.1 only can reach traffic from 
# inside the container
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]