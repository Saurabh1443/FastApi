from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

SYNC_URL = "sqlite:///./blog.db"
ASYNC_URL = SYNC_URL.replace("sqlite://", "sqlite+aiosqlite://")  # derive from one source

# sync stack
sync_engine = create_engine(SYNC_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=sync_engine, autoflush=False)

# async stack
async_engine = create_async_engine(ASYNC_URL)
AsyncSessionLocal = async_sessionmaker(async_engine, autoflush=False, expire_on_commit=False)

class Base(DeclarativeBase):   # shared by both, models don't change
    pass

def get_db():
    with SessionLocal() as db:
        yield db

async def get_async_db():
    async with AsyncSessionLocal() as db:
        yield db