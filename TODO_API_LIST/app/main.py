from fastapi import FastAPI
from api.routes.todo import todo_router
from tortoise.contrib.fastapi import register_tortoise
from fastapi.responses import Response


app = FastAPI()
app.include_router(todo_router)

register_tortoise(
    app=app,
    db_url="sqlite://todolist.db",
    add_exception_handlers=True,
    generate_schemas=True,
    modules={"models": ["api.models.todo"]},
)


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}    

    @app.get("/favicon.ico")
    def favicon():
        return Response(status_code=204)

# o que eu entendi:
# 
# os dois "from" vão importar o FastAPI pra usar a interface e interação dos códigos 
# o read_root vai retornar algo pra interface
# o read_item vai dar descrição e informações sobre a lista (eu acho)
#
# /home/TT/Documentos/phyton/TODO_API_LIST/app/main.py
