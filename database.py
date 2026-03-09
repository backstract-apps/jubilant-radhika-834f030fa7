

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7fa89849a2e14e07bdc7f279e0ab4898-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMwNDc2NDEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkMWRmLWQ3MDEtN2MwZS1iMjM0LWZiZTM3OTQ0ZWI4MSJdfSwicnciOnsibnMiOlsiMDE5Y2QxZGYtZDcwMS03YzBlLWIyMzQtZmJlMzc5NDRlYjgxIl19fSwicmlkIjoiOTFkYmQ4MGEtMjY2MC00OGNmLThiZTUtZjI3ZTJlOTdmNDRjIn0.eO0uYzYLGLkJG5YdFZWIcbQ2Qr4iNhon8DjAKyYxcRk_Z_a1IPM_Ba7HZM138HNZztnvTEcEwP1ttLYyu0O4Aw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

