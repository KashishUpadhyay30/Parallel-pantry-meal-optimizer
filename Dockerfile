FROM node:22-alpine AS web
WORKDIR /app
COPY package.json ./
COPY frontend ./frontend
WORKDIR /app/frontend
RUN npm ci
ENV VITE_API_URL=/api
ENV VITE_PUBLIC_DEMO=true
RUN npm run build

FROM debian:bookworm-slim AS native
RUN apt-get update && apt-get install -y --no-install-recommends g++ && rm -rf /var/lib/apt/lists/*
WORKDIR /build
COPY src ./src
RUN mkdir -p bin && g++ -O3 -std=c++17 src/utils/data_loader.cpp src/fitness/fitness_evaluator.cpp src/sequential_ga/sequential_ga.cpp src/sequential_ga/main_sequential.cpp -o bin/sequential_ga && g++ -O3 -std=c++17 -fopenmp src/utils/data_loader.cpp src/fitness/fitness_evaluator.cpp src/parallel_ga/parallel_island_ga.cpp src/parallel_ga/main_parallel.cpp -o bin/parallel_ga

FROM python:3.12-slim-bookworm
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 libstdc++6 && rm -rf /var/lib/apt/lists/*
# Backend imports only FastAPI, Pydantic and the Python standard library.
RUN pip install --no-cache-dir 'fastapi>=0.115,<1' 'pydantic>=2,<3' 'uvicorn>=0.30,<1'
COPY backend ./backend
COPY data/processed ./data/processed
COPY data/sample_pantry ./data/sample_pantry
COPY results/tables ./results/tables
COPY --from=native /build/bin ./bin
COPY --from=web /app/frontend/dist ./frontend/dist
COPY render_app.py ./
ENV PANTRY_PUBLIC_DEMO=1 OMP_DYNAMIC=FALSE PYTHONUNBUFFERED=1
EXPOSE 10000
CMD ["sh", "-c", "exec uvicorn render_app:app --host 0.0.0.0 --port ${PORT:-10000} --workers 1"]
