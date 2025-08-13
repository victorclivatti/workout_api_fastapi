from pydantic import Field, PositiveFloat
from typing import Annotated, Optional

from api.contrib.schemas import BaseSchema, OutMixin


class AthleteSchema(BaseSchema):
    name: Annotated[str, Field(max_length=50, description='Athlete\'s name', examples=['John'])]
    cpf: Annotated[str, Field(max_length=11, description='Athlete\'s CPF', examples=['12345678900'])]
    age: Annotated[int, Field(description='Athlete\'s age', examples=[22])]
    weight: Annotated[PositiveFloat, Field(description='Athlete\'s weight', examples=[75.5])]
    height: Annotated[PositiveFloat, Field(description='Athlete\'s height', examples=[1.83])]
    gender: Annotated[str, Field(max_length=1, description='Athlete\'s gender', examples=['M', 'F'])]

class AthleteInSchema(AthleteSchema):
    pass

class AthleteOutSchema(AthleteSchema, OutMixin):
    pass

class AthleteUpdate(BaseSchema):
    name: Annotated[Optional[str], Field(None, description='Nome do atleta', example='Joao', max_length=50)]
    age: Annotated[Optional[int], Field(None, description='Idade do atleta', example=25)]