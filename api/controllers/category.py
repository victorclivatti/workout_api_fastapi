from uuid import uuid4
from fastapi import APIRouter, Body, status, HTTPException
from pydantic import UUID4


from sqlalchemy.future import select

from api.contrib.dependencies import DatabaseDependency
from api.models.category import CategoryModel
from api.schemas.category import CategoryInSchema, CategoryOutSchema
category_router = APIRouter()

@category_router.post('/', summary='Criar uma nova Categoria'
             ,status_code=status.HTTP_201_CREATED,
             response_model=CategoryOutSchema)
async def post(db_session: DatabaseDependency,
               categoria_in: CategoryInSchema = Body(...)
) -> CategoryOutSchema:
    
    categoria_out = CategoryOutSchema(id=uuid4(), **categoria_in.model_dump())
    categoria_model = CategoryModel(**categoria_out.model_dump())

    db_session.add(categoria_model)
    await db_session.commit()
    
    return categoria_out


@category_router.get('/', summary='Consultar todas as Categorias'
             ,status_code=status.HTTP_200_OK,
             response_model=list[CategoryOutSchema])
async def query(db_session: DatabaseDependency) -> list[CategoryOutSchema]:
    categorias: list[CategoryOutSchema] = (await db_session.execute(select(CategoryModel))).scalars().all()
    return categorias

@category_router.get('/{id}', summary='Consultar uma Categoria pelo id'
             ,status_code=status.HTTP_200_OK,
             response_model=CategoryOutSchema,)
async def query(id: UUID4, db_session: DatabaseDependency) -> CategoryOutSchema:
    categoria: CategoryOutSchema = (
        await db_session.execute(select(CategoryModel).filter_by(id=id))
        ).scalars().first()
    if not categoria:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Categoria não encontrada no id: {id}')
    
    return categoria
    
    #return {"message": "Categoria criado com sucesso!"}
    