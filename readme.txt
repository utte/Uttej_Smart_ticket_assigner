# Smart Ticket Assignment Engine

## Setup

### Backend

```bash
python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn backend.main:app --reload
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

Backend:
http://127.0.0.1:8000/docs

Frontend:
http://localhost:5173

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt