
from fastapi import Depends, FastAPI

from contextlib import asynccontextmanager
from database import create_table, delete_table
from router import router as task_router

@asynccontextmanager
async def lifspen(app: FastAPI):
    await delete_table()
    print("База очищена")
    await create_table()
    print("База готова к работе")
    yield
    print("Выключение")

app = FastAPI(lifespan=lifspen)
app.include_router(task_router)





