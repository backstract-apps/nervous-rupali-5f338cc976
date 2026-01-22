

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5de34adc51624cb1828edcb57b185e86-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjkwNjk1NTEsInAiOnsicm9hIjp7Im5zIjpbImE1ZDVlMjZhLWZiOTgtNDViNC1iNDhjLWZhODVlMTc5ZGVlYiJdfSwicnciOnsibnMiOlsiYTVkNWUyNmEtZmI5OC00NWI0LWI0OGMtZmE4NWUxNzlkZWViIl19fSwicmlkIjoiZmI4MTNiYjMtZWFjOS00MjllLTlmYzItYTA0OWM0MDBiZDE3In0.hi-iva0hRLSI7Z39BVGcb0DaSLvxyp_hA9wrQooweP9MOfglG_gLAsEijMjwhuOudbGIgMzGjtyKOZjzKZZoDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

