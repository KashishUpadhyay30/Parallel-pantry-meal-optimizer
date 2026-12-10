"""Same-origin React UI + native FastAPI service for the public demo."""
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend.main import app as api

app = FastAPI(title="PantryWise cloud demo")
@app.get('/api/health')
def health():
    root = Path(__file__).resolve().parent
    if not all((root / 'bin' / name).is_file() for name in ('sequential_ga', 'parallel_ga')):
        from fastapi import HTTPException
        raise HTTPException(503, 'Native optimizer unavailable')
    return {'status': 'ok', 'engine': 'C++ / OpenMP'}

app.mount('/api', api)
app.mount('/', StaticFiles(directory=Path(__file__).resolve().parent / 'frontend' / 'dist', html=True), name='frontend')
