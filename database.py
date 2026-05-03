

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ecc5f7eed0944001b5050d6ef13310e1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc3NzI3MjIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlYjgyLWU0MDEtNzQwOS05ZjRhLTI4OTgyOGQ0NzFiZSJdfSwicnciOnsibnMiOlsiMDE5ZGViODItZTQwMS03NDA5LTlmNGEtMjg5ODI4ZDQ3MWJlIl19fSwicmlkIjoiMWY0ZDc5ODItMDdhMi00YmE5LTgyNWUtYmZlODM5YjNiZjQzIn0.xLqhR1BLvZBSqbQA8F7WYt2hUOpW56TGbVTWDEMaxk8GZZGn19MwcV3uAPKelHllpqK95AQ1ijMR8SJnXA_3Cg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

