# Cloud Activity 1 — Flask greeting app

A simple Flask application with a welcome message, name-entry form and personalized greeting. Names are not stored.

## Local run

```sh
python -m pip install Flask
python app.py
```

Open http://127.0.0.1:5000.

## Render

Create a Python Web Service from this repository on the Free plan.

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
- Health check: `/health`

The included `render.yaml` provides the same settings as a Render Blueprint.
