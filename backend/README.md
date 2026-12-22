# Python Backend Setup

## 1. Navigate to Backend

```powershell
cd backend
```

## 2. Create Virtual Environment

Run from the project root:

```powershell
python -m venv .venv
```

## 3. Activate Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

## 4. Install Dependencies

```powershell
cd backend
python -m pip install -r requirements.txt
```

## 5. Run FastAPI Server

```powershell
uvicorn app.main:app --reload
```

## 6. Access API Documentation

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 7. Update Dependencies

After installing a new package:

```powershell
python -m pip freeze > requirements.txt
```

## 8. Deactivate Virtual Environment

```powershell
deactivate
```

## 9. Activate Again Later

From the project root:

```powershell
.\.venv\Scripts\Activate.ps1
```

## Notes

- Keep `.venv/` at the project root.
- Keep `requirements.txt` inside the backend folder.
- Keep environment variables in `backend/.env`.
- Never commit `.env` or `.venv/` to Git.
