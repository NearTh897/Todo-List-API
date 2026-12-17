from pydantic import BaseModel, Field
from typing import Optional
from tortoise.contrib.pydantic import pydantic_model_creator
from api.models.todo import Todo

GetTodo = pydantic_model_creator(Todo, name="Todo")


class PostTodo(BaseModel):
    task: str = Field(..., max_length=100)
    done: bool


class PutTodo(BaseModel):
    task: Optional[str] = Field(None, max_length=100)
    done: Optional[bool] = None
    
# o que eu entendi:
#
# importação da base de modelos pra interface
# limite de tamanho pros itens
#
#
# /home/TT/Documentos/phyton/TODO_API_LIST/app/api/schemas/todo.py
#
