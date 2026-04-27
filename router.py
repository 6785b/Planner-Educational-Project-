from asyncio import Task, tasks
from typing import Annotated

from fastapi import APIRouter, Depends

from repository import Taskrepository
from schemas import STask, STaskAdd, STasskId

router = APIRouter(
    prefix="/tasks",
    tags=["Таски"],
)

@router.post("")
async def add_task(
    task: Annotated[STaskAdd, Depends()],
) -> STasskId:
    task_id = await Taskrepository.add_one(task)
    return {"ok": True, "task_id": task_id}


@router.get("")
async def get_tasks() -> list[STask]:
    tasks = await Taskrepository.find_all()
    return tasks 
