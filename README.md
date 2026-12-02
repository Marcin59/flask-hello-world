# flask-hello-world

A small Flask app I use for learning. It greets you, keeps a list of users in SQLite and
has a few utility endpoints.

## Run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000/?name=World

## Endpoints

| Route | What it does |
|---|---|
| `GET /` | Says hello to `name` |
| `GET /users?username=` | Looks a user up |
| `POST /login` | Checks a username and password |
| `GET /ping?host=` | Pings a host |
| `GET /files?name=` | Returns a file from `files/` |
| `POST /profile` | Loads a saved profile |

This is a practice project and is not meant to be deployed anywhere.
