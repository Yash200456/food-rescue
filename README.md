# Food Rescue

A FastAPI backend that connects food donors with receivers. Donors post surplus food with a quantity, location, and expiry time. Receivers can list available posts and claim one.

## Setup

```
pip install -r requirements.txt
```

## Run

```
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs to try the API in Swagger UI.

## Endpoints

- `GET /` checks that the API is running.
- `POST /food-posts` creates a food post.
- `GET /food-posts` lists available posts.
- `POST /food-posts/{post_id}/claim` claims a post with `receiver_name` and `receiver_contact`.

Data is stored in a local SQLite database through SQLAlchemy.