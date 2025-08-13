from datetime import datetime
from uuid import uuid4
from fastapi import APIRouter, Body, HTTPException, status
from pydantic import UUID4


from sqlalchemy.future import select

from api.contrib.dependencies import DatabaseDependency
from api.models.athlete import AthleteModel
from api.models.category import CategoryModel
from api.models.training_center import TrainingCenterModel
from api.schemas.athlete import AthleteInSchema, AthleteOutSchema, AthleteUpdate

athlete_router = APIRouter()

@athlete_router.post(
    '/', 
    summary='Criar um novo atleta',
    status_code=status.HTTP_201_CREATED,
    response_model=AthleteOutSchema
)
async def post(
    db_session: DatabaseDependency, 
    atleta_in: AthleteInSchema = Body(...)
):
    categoria_nome = atleta_in.categoria.nome
    centro_treinamento_nome = atleta_in.centro_treinamento.nome

    categoria = (await db_session.execute(
        select(CategoryModel).filter_by(nome=categoria_nome))
    ).scalars().first()
    
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f'A categoria {categoria_nome} não foi encontrada.'
        )
    
    centro_treinamento = (await db_session.execute(
        select(TrainingCenterModel).filter_by(nome=centro_treinamento_nome))
    ).scalars().first()
    
    if not centro_treinamento:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f'O centro de treinamento {centro_treinamento_nome} não foi encontrado.'
        )
    try:
        atleta_out = AthleteOutSchema(id=uuid4(), created_at=datetime.utcnow(), **atleta_in.model_dump())
        atleta_model = AthleteModel(**atleta_out.model_dump(exclude={'categoria', 'centro_treinamento'}))

        atleta_model.categoria_id = categoria.pk_id
        atleta_model.centro_treinamento_id = centro_treinamento.pk_id
        
        db_session.add(atleta_model)
        await db_session.commit()
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail='Ocorreu um erro ao inserir os dados no banco'
        )

    return atleta_out


@athlete_router.get(
    '/', 
    summary='Consultar todos os Atletas',
    status_code=status.HTTP_200_OK,
    response_model=list[AthleteOutSchema],
)
async def query(db_session: DatabaseDependency) -> list[AthleteOutSchema]:
    atletas: list[AthleteOutSchema] = (await db_session.execute(select(AthleteModel))).scalars().all()
    
    return [AthleteOutSchema.model_validate(atleta) for atleta in atletas]


@athlete_router.get(
    '/{id}', 
    summary='Consulta um Atleta pelo id',
    status_code=status.HTTP_200_OK,
    response_model=AthleteOutSchema,
)
async def get(id: UUID4, db_session: DatabaseDependency) -> AthleteOutSchema:
    atleta: AthleteOutSchema = (
        await db_session.execute(select(AthleteModel).filter_by(id=id))
    ).scalars().first()

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Atleta não encontrado no id: {id}'
        )
    
    return atleta


@athlete_router.patch(
    '/{id}', 
    summary='Editar um Atleta pelo id',
    status_code=status.HTTP_200_OK,
    response_model=AthleteOutSchema,
)
async def patch(id: UUID4, db_session: DatabaseDependency, atleta_up: AthleteUpdate = Body(...)) -> AthleteOutSchema:
    atleta: AthleteOutSchema = (
        await db_session.execute(select(AthleteModel).filter_by(id=id))
    ).scalars().first()

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Atleta não encontrado no id: {id}'
        )
    
    atleta_update = atleta_up.model_dump(exclude_unset=True)
    for key, value in atleta_update.items():
        setattr(atleta, key, value)

    await db_session.commit()
    await db_session.refresh(atleta)

    return atleta


@athlete_router.delete(
    '/{id}', 
    summary='Deletar um Atleta pelo id',
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete(id: UUID4, db_session: DatabaseDependency) -> None:
    atleta: AthleteOutSchema = (
        await db_session.execute(select(AthleteModel).filter_by(id=id))
    ).scalars().first()

    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Atleta não encontrado no id: {id}'
        )
    
    await db_session.delete(atleta)
    await db_session.commit()