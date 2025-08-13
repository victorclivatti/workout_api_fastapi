from uuid import uuid4
from fastapi import APIRouter, Body, status, HTTPException
from pydantic import UUID4


from sqlalchemy.future import select

from api.contrib.dependencies import DatabaseDependency
from api.models.training_center import TrainingCenterModel
from api.schemas.training_center import TrainingCenterInSchema, TrainingCenterOutSchema
training_center_router = APIRouter()

@training_center_router.post('/', summary='Criar um novo Centro de Treinamento'
             ,status_code=status.HTTP_201_CREATED,
             response_model=TrainingCenterOutSchema)
async def post(db_session: DatabaseDependency,
               centro_treinamento_in: TrainingCenterInSchema = Body(...)
) -> TrainingCenterOutSchema:
    
    centro_treinamento_out = TrainingCenterOutSchema(id=uuid4(), **centro_treinamento_in.model_dump())
    centro_treinamento_model = TrainingCenterModel(**centro_treinamento_out.model_dump())

    db_session.add(centro_treinamento_model)
    await db_session.commit()
    
    return centro_treinamento_out


@training_center_router.get('/', summary='Consultar todos os Centros de Treinamento'
             ,status_code=status.HTTP_200_OK,
             response_model=list[TrainingCenterOutSchema])
async def query(db_session: DatabaseDependency) -> list[TrainingCenterOutSchema]:
    centros_treinamento_out: list[TrainingCenterOutSchema] = (await db_session.execute(select(TrainingCenterModel))).scalars().all()
    return centros_treinamento_out

@training_center_router.get('/{id}', summary='Consultar um Centro de Treinamento pelo id'
             ,status_code=status.HTTP_200_OK,
             response_model=TrainingCenterOutSchema,)
async def query(id: UUID4, db_session: DatabaseDependency) -> TrainingCenterOutSchema:
    centro_treinamento_out: TrainingCenterOutSchema = (
        await db_session.execute(select(TrainingCenterModel).filter_by(id=id))
        ).scalars().first()
    if not centro_treinamento_out:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Centro de Treinamento não encontrado no id: {id}')
    
    return centro_treinamento_out
    
    #return {"message": "Centro de Treinamento criado com sucesso!"}