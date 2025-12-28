

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-264652d367264ff09acbd6bd5459f0cf-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY4OTU2NDYsInAiOnsicm9hIjp7Im5zIjpbImZlMjNhY2ExLTQ1MzktNDBmZC1iYTVmLWI5MGM2NzQxMGY3NiJdfSwicnciOnsibnMiOlsiZmUyM2FjYTEtNDUzOS00MGZkLWJhNWYtYjkwYzY3NDEwZjc2Il19fSwicmlkIjoiOTQ5NTM4OTktMWJiNy00ZWMyLTg3YzItMmIxNTc5ZWY4NGIzIn0.RhfR7ui0QlUFrpNogV7qnNfRSiFLTewiaOgtCTT0AJZmounUBwi9g-5Qp8hzF0Zv6g26jGfpSEfULbB5TLbPBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

