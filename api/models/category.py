from datetime import datetime
from api.contrib.models import BaseModel
from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

class CategoryModel(BaseModel):
    __tablename__ = 'category'

    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(10), nullable=False, unique=True)

    athlete: Mapped['AthleteModel'] = relationship('AthleteModel', back_populates='category')

    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
