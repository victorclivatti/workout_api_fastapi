from pydantic import UUID4, Field
from typing import Annotated

from api.contrib.schemas import BaseSchema


class TrainingCenterInSchema(BaseSchema):
    name: Annotated[str, Field(max_length=20, description='Training center\'s name', examples=['CT King'])]
    address: Annotated[str, Field(max_length=60, description='Training center\'s adress', examples=['X Street'])]
    owner: Annotated[str, Field(max_length=30, description='Training center\'s owner', examples=['Mark'])]

class TrainingCenterAthlete(BaseSchema):
    nome: Annotated[str, Field(description='Nome do centro de treinamento', example='CT King', max_length=20)] 
class TrainingCenterOutSchema(TrainingCenterInSchema):
    id: Annotated[UUID4, Field(description='Identificador do centro de treinamento')]  