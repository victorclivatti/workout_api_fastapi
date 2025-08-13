from pydantic import UUID4, Field
from typing import Annotated

from api.contrib.schemas import BaseSchema


class CategoryInSchema(BaseSchema):
    name: Annotated[str, Field(max_length=10, description='Category\'s name', examples=['Scale'])]

class CategoryOutSchema(CategoryInSchema):
    id: Annotated[UUID4, Field(description='Category identifier')]